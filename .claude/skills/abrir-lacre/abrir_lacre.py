#!/usr/bin/env python3
"""Abertura única do lacre de um experimento.

Uso:
  abrir_lacre.py --manifesto ARQ --semente ARQ --chave-injecao ARQ [--modo final|olhada] [--raiz DIR]

Ordem fixa, sem flag para pular etapa:
  1. O manifesto tem de estar selado em selos/LOG.jsonl (tipo manifesto-lacre).
  2. Script de análise, parâmetros e pré-registro têm de bater com os hashes do manifesto.
  3. Semente e chave de injeção têm de bater com os hashes do manifesto.
  4. Modo 'olhada' é recusado até o desenho da T-150 existir.
  5. A marca de abertura é criada de forma atômica (O_EXCL). Se já existir, a abertura é recusada.
     Ela é criada ANTES de rodar a análise: abertura que falhar no meio também conta como feita.
  6. O comando congelado do manifesto roda uma única vez. Saídas e hashes ficam registrados.
Nunca imprime o conteúdo da semente nem da chave.
"""
import argparse, hashlib, json, os, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

CAMPOS = ["experimento", "log", "script_analise", "sha256_script_analise", "parametros", "sha256_parametros",
          "preregistro", "sha256_preregistro", "sha256_semente", "sha256_chave_injecao", "comando", "dir_resultado"]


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifesto", required=True)
    ap.add_argument("--semente", required=True)
    ap.add_argument("--chave-injecao", required=True)
    ap.add_argument("--modo", choices=["final", "olhada"], default="final")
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

    # 3. chaves do guardiao
    for nome, arq, esperado in [("semente", a.semente, man["sha256_semente"]),
                                ("chave de injecao", a.chave_injecao, man["sha256_chave_injecao"])]:
        if not Path(arq).is_file():
            recusar(f"arquivo da {nome} nao encontrado")
        if sha(arq) != esperado:
            recusar(f"a {nome} entregue nao confere com o hash do manifesto")

    # 4. olhada intermediaria
    if a.modo == "olhada":
        recusar("modo 'olhada' ainda nao existe: depende do desenho da T-150 (chaves por ciclo e saida booleana)")

    # 5. marca de abertura atomica
    dir_res = raiz / man["dir_resultado"]
    dir_res.mkdir(parents=True, exist_ok=True)
    marca = dir_res / "ABERTURA.json"
    agora = datetime.now(timezone.utc).isoformat(timespec="seconds")
    registro = {"experimento": man["experimento"], "modo": a.modo, "aberto_em_utc": agora,
                "manifesto_sha256": man_sha, "manifesto_selado_em": selado,
                "log_sha256_na_abertura": sha(log_dados), "estado": "em execucao"}
    try:
        fd = os.open(marca, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    except FileExistsError:
        anterior = json.loads(marca.read_text(encoding="utf-8"))
        recusar(f"este lacre ja foi aberto em {anterior.get('aberto_em_utc')}. A abertura e unica.")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False, indent=2) + "\n")

    # 6. comando congelado, uma vez
    subst = {"script": str(raiz / man["script_analise"]), "log": str(log_dados),
             "parametros": str(raiz / man["parametros"]), "semente": str(Path(a.semente).resolve()),
             "chave": str(Path(a.chave_injecao).resolve()), "saida": str(dir_res)}
    cmd = [str(x).format(**subst) for x in man["comando"]]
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
