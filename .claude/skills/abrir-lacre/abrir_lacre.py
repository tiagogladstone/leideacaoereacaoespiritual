#!/usr/bin/env python3
"""Abertura única do lacre de um experimento (Plano Mestre §7.1 item 8).

Uso:
  abrir_lacre.py --manifesto ARQ [--assinatura ARQ] [--raiz DIR] [--timeout-h H]

O cegamento é a trava de tempo do drand (tlock): todo registro do ciclo está cifrado para a
rodada de liberação R_fim, e ninguém guarda chave. Não há semente, chave de injeção nem olhada
intermediária; tudo abre de uma vez, depois de R_fim.

Ordem fixa, sem flag para pular etapa:
  1. O manifesto tem de estar selado em selos/LOG.jsonl (tipo manifesto-lacre).
  2. Script de análise, parâmetros e pré-registro têm de bater com os hashes do manifesto.
  3. O bloco `trava_de_tempo` do arquivo de parâmetros dá a cadeia, a gênese, o período e R_fim.
     Antes do horário de R_fim a abertura é recusada.
  4. A assinatura de R_fim (JSON do drand: round, signature, randomness) vem de --assinatura ou é
     baixada da API pública do drand. Tem de ser da rodada R_fim e ter randomness = SHA-256(signature).
     A verificação BLS e a decifragem ficam no comando congelado (implementação da T-156).
  5. A marca de abertura é criada de forma atômica (O_EXCL). Se já existir, a abertura é recusada.
     Ela é criada ANTES de rodar a análise: abertura que falhar no meio também conta como feita.
  6. O comando congelado do manifesto roda uma única vez, com a assinatura de R_fim.
     Saídas e hashes ficam registrados.
Toda recusa acontece antes da marca e não consome o lacre, salvo a de "já aberto".
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path

CAMPOS = ["experimento", "log", "script_analise", "sha256_script_analise", "parametros", "sha256_parametros",
          "preregistro", "sha256_preregistro", "comando", "dir_resultado"]
CAMPOS_TRAVA = ["cadeia", "genese_unix", "periodo_s", "rodada_liberacao"]
API_DRAND = "https://api.drand.sh/{cadeia}/public/{rodada}"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def recusar(msg):
    print(json.dumps({"aberto": False, "recusado": msg}, ensure_ascii=False, indent=2))
    sys.exit(2)


def achar_raiz(inicio):
    p = Path(inicio).resolve()
    for c in [p, *p.parents]:
        if (c / "CLAUDE.md").exists() and (c / ".git").exists():
            return c
    return p


def utc(ts):
    return datetime.fromtimestamp(ts, timezone.utc).isoformat(timespec="seconds")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifesto", required=True)
    ap.add_argument("--assinatura", help="JSON da rodada R_fim já baixado; sem ele, baixa da API do drand")
    ap.add_argument("--raiz")
    ap.add_argument("--timeout-h", type=float, default=6.0)
    a = ap.parse_args()
    raiz = Path(a.raiz).resolve() if a.raiz else achar_raiz(os.getcwd())

    # 1. manifesto selado
    man_p = Path(a.manifesto)
    if not man_p.is_file():
        recusar(f"manifesto nao encontrado: {a.manifesto}")
    man_sha = sha(man_p)
    log_selos = raiz / "selos" / "LOG.jsonl"
    selado = False
    if log_selos.exists():
        for linha in log_selos.read_text(encoding="utf-8").splitlines():
            r = json.loads(linha)
            if r.get("sha256") == man_sha and r.get("tipo") == "manifesto-lacre":
                selado = r.get("data_utc")
    if not selado:
        recusar("o manifesto nao esta selado (rode /selar <manifesto> --tipo manifesto-lacre antes da coleta)")
    man = json.loads(man_p.read_text(encoding="utf-8"))
    faltam = [c for c in CAMPOS if c not in man]
    if faltam:
        recusar(f"manifesto sem os campos: {', '.join(faltam)}")

    # 2. arquivos congelados
    for chave in ["script_analise", "parametros", "preregistro"]:
        p = raiz / man[chave]
        if not p.is_file():
            recusar(f"{chave} nao encontrado: {man[chave]}")
        if sha(p) != man[f"sha256_{chave}"]:
            recusar(f"{chave} foi ALTERADO depois do selo: {man[chave]}")
    log_dados = raiz / man["log"]
    if not log_dados.is_file():
        recusar(f"log de dados nao encontrado: {man['log']}")

    # 3. trava de tempo, lida do arquivo de parametros (fonte unica)
    try:
        trava = json.loads((raiz / man["parametros"]).read_text(encoding="utf-8"))["trava_de_tempo"]
        faltam = [c for c in CAMPOS_TRAVA if c not in trava]
        if faltam:
            recusar(f"bloco trava_de_tempo dos parametros sem: {', '.join(faltam)}")
        r_fim, genese, periodo = int(trava["rodada_liberacao"]), int(trava["genese_unix"]), int(trava["periodo_s"])
    except (KeyError, ValueError, TypeError):
        recusar("o arquivo de parametros nao tem o bloco trava_de_tempo valido (cadeia, genese_unix, periodo_s, rodada_liberacao)")
    horario_fim = genese + (r_fim - 1) * periodo
    if time.time() < horario_fim:
        recusar(f"a rodada de liberacao R_fim={r_fim} ainda nao saiu (horario {utc(horario_fim)}). "
                "Nada abre antes de R_fim: a F1 nao tem olhada intermediaria.")

    # 4. assinatura de R_fim
    if a.assinatura:
        if not Path(a.assinatura).is_file():
            recusar("arquivo da assinatura de R_fim nao encontrado")
        bruto = Path(a.assinatura).read_bytes()
        origem = "arquivo"
    else:
        url = API_DRAND.format(cadeia=trava["cadeia"], rodada=r_fim)
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                bruto = resp.read()
        except Exception as e:
            recusar(f"nao consegui baixar a assinatura de R_fim ({url}): {e}")
        origem = url
    try:
        beacon = json.loads(bruto)
        rodada_ok = int(beacon["round"]) == r_fim
        rand_ok = hashlib.sha256(bytes.fromhex(beacon["signature"])).hexdigest() == beacon["randomness"].lower()
    except (KeyError, ValueError, TypeError, AttributeError):
        recusar("a assinatura de R_fim nao e um JSON do drand com round, signature e randomness")
    if not rodada_ok:
        recusar(f"a assinatura entregue e da rodada {beacon['round']}, nao de R_fim={r_fim}")
    if not rand_ok:
        recusar("a assinatura de R_fim nao confere: randomness diferente de SHA-256(signature)")

    # marcadores do comando conferidos antes da marca, para um manifesto antigo nao consumir o lacre
    dir_res = raiz / man["dir_resultado"]
    arq_ass = dir_res / f"assinatura-R{r_fim}.json"
    subst = {"script": str(raiz / man["script_analise"]), "log": str(log_dados),
             "parametros": str(raiz / man["parametros"]), "assinatura": str(arq_ass),
             "rodada": str(r_fim), "saida": str(dir_res)}
    try:
        cmd = [str(x).format(**subst) for x in man["comando"]]
    except (KeyError, IndexError) as e:
        recusar(f"comando do manifesto usa marcador desconhecido: {e}. Validos: {', '.join('{' + k + '}' for k in subst)}")

    # 5. marca de abertura atomica
    dir_res.mkdir(parents=True, exist_ok=True)
    marca = dir_res / "ABERTURA.json"
    agora = datetime.now(timezone.utc).isoformat(timespec="seconds")
    registro = {"experimento": man["experimento"], "aberto_em_utc": agora,
                "manifesto_sha256": man_sha, "manifesto_selado_em": selado,
                "log_sha256_na_abertura": sha(log_dados), "cadeia_drand": trava["cadeia"],
                "rodada_liberacao": r_fim, "horario_rodada_liberacao_utc": utc(horario_fim),
                "assinatura_origem": origem, "assinatura_sha256": hashlib.sha256(bruto).hexdigest(),
                "estado": "em execucao"}
    try:
        fd = os.open(marca, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    except FileExistsError:
        anterior = json.loads(marca.read_text(encoding="utf-8"))
        recusar(f"este lacre ja foi aberto em {anterior.get('aberto_em_utc')}. A abertura e unica.")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False, indent=2) + "\n")
    arq_ass.write_bytes(bruto)

    # 6. comando congelado, uma vez
    try:
        r = subprocess.run(cmd, cwd=raiz, capture_output=True, text=True, timeout=a.timeout_h * 3600)
        codigo, out, err = r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        codigo, out, err = "timeout", "", "tempo esgotado"
    (dir_res / "stdout.txt").write_text(out, encoding="utf-8")
    (dir_res / "stderr.txt").write_text(err, encoding="utf-8")
    saidas = {p.name: sha(p) for p in sorted(dir_res.iterdir())
              if p.is_file() and p.name not in ("ABERTURA.json", "ABERTURA-FIM.json")}
    fim = {"experimento": man["experimento"], "terminou_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "codigo_de_saida": codigo, "saidas_sha256": saidas,
           "proximo_passo": "parecer do auditor-de-sinal (/controle-de-qualidade) e /selar dos arquivos de resultado"}
    (dir_res / "ABERTURA-FIM.json").write_text(json.dumps(fim, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"aberto": True, "dir_resultado": man["dir_resultado"], **fim}, ensure_ascii=False, indent=2))
    sys.exit(0 if codigo == 0 else 1)


if __name__ == "__main__":
    main()
