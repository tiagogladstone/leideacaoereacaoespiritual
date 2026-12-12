#!/usr/bin/env python3
"""Sela arquivos do projeto: SHA-256, compromisso com nonce, log encadeado e OpenTimestamps.

Uso:
  selar.py selar ARQUIVO [ARQUIVO ...] --tipo TIPO [--rotulo TEXTO] [--dir-nonce DIR] [--sem-ots]
  (tipo "parametros": antes de selar, roda config/validar_parametros.py --pre-selo --arquivo <cópia>; reprovado = recusa,
   sem flag para pular. config/parametros-porteiro.json, ou qualquer JSON objeto com a chave de topo "_sobre", só se
   sela com --tipo parametros: outro tipo é recusado, para o pré-selo não ter porta lateral. Os bytes são lidos uma
   vez: o validador roda sobre uma cópia deles e o hash é o desses mesmos bytes)
  selar.py verificar
  selar.py conferir-compromisso ID --arquivo ARQUIVO --nonce ARQUIVO_NONCE

A raiz NÃO é argumento (rodada 6 da revisão da T-054): é sempre o repositório onde este script está
(.claude/skills/selar/selar.py -> três pastas acima). O validador do pré-selo, o log selos/LOG.jsonl e os
registros são sempre os dessa raiz; um --raiz livre deixava selar 'parametros' com o validador de uma raiz
montada. Para ensaiar noutra raiz, copie a skill para dentro dela (é o que os testes fazem).

Só usa a biblioteca padrão. Nunca imprime o conteúdo dos arquivos nem o nonce.
"""
import argparse, hashlib, json, os, secrets, shutil, subprocess, sys, tempfile
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]  # .claude/skills/selar/selar.py -> raiz do repositório; fixa, sem argumento

TIPOS = {"pre-registro", "script-analise", "parametros", "banco-chamadas",
         "hash-semente", "manifesto-lacre", "relatorio", "teste", "outro"}
ZERO = "0" * 64
TIPO_PARAMETROS = "parametros"
VALIDADOR_PARAMETROS = Path("config") / "validar_parametros.py"
ARQUIVO_PARAMETROS = Path("config") / "parametros-porteiro.json"
CHAVE_MARCA = "_sobre"  # chave de topo que marca o arquivo de parâmetros do Porteiro
MAX_LINHAS_RESUMO = 12


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_arquivo(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def caminho_relativo(arquivo, raiz):
    a = Path(arquivo).resolve()
    try:
        return str(a.relative_to(raiz)), True
    except ValueError:
        # Fora do repositório (ex.: semente do braço PRNG fora do projeto): grava só o nome, nunca o caminho absoluto.
        return a.name, False


def ultima_linha_hash(log):
    if not log.exists() or log.stat().st_size == 0:
        return ZERO
    linhas = log.read_bytes().splitlines()
    return sha256_bytes(linhas[-1]) if linhas else ZERO


def dir_nonce_padrao(raiz):
    env = os.environ.get("SELAR_DIR_NONCE")
    if env:
        return Path(env).expanduser()
    return Path.home() / ".selos-nonce" / raiz.name


def pre_selo_parametros(raiz, conteudo):
    """Roda o validador em modo pré-selo sobre os MESMOS bytes que serão hasheados. Devolve (ok, resumo).

    Os bytes vão para um temporário e o validador roda sobre ele: o arquivo original não é relido depois
    da validação, então não há janela para trocá-lo entre o validador e o hash. Sem flag para pular:
    qualquer saída diferente de 0, ou validador ausente, recusa o selo. Se o validador alterar o próprio
    temporário, recusa também.
    """
    validador = raiz / VALIDADOR_PARAMETROS  # raiz = RAIZ, a do próprio script (sem argumento)
    if not validador.is_file():
        return False, f"validador ausente: {VALIDADOR_PARAMETROS.as_posix()}"
    with tempfile.TemporaryDirectory(prefix="selar-pre-selo-") as d:
        tmp = Path(d) / ARQUIVO_PARAMETROS.name
        tmp.write_bytes(conteudo)
        r = subprocess.run([sys.executable, str(validador), "--pre-selo", "--arquivo", str(tmp)],
                           cwd=raiz, capture_output=True, text=True)
        mudou = (not tmp.is_file()) or tmp.read_bytes() != conteudo
    if mudou:
        return False, "o validador alterou o arquivo que recebeu; os bytes validados deixaram de ser os que seriam selados"
    if r.returncode == 0:
        return True, ""
    linhas = [l for l in (r.stdout + r.stderr).splitlines() if l.strip()]
    ini = next((i for i, l in enumerate(linhas) if l.startswith(("REPROVADO", "ERRO"))), None)
    resumo = linhas[ini:] if ini is not None else linhas[-MAX_LINHAS_RESUMO:]
    extra = len(resumo) - MAX_LINHAS_RESUMO
    if extra > 0:
        resumo = resumo[:MAX_LINHAS_RESUMO] + [f"  ... (+{extra} linha(s); rode 'python3 {VALIDADOR_PARAMETROS.as_posix()} --pre-selo' para ver tudo)"]
    return False, f"validador saiu com código {r.returncode}\n" + "\n".join(resumo)


def eh_arquivo_de_parametros(raiz, arquivo, conteudo):
    """True se o arquivo é config/parametros-porteiro.json (mesmo arquivo no disco: pega link e caixa de letra) ou
    se o conteúdo é um JSON objeto com a chave de topo "_sobre" (a marca do arquivo de parâmetros do Porteiro).
    Estrutural: não depende de nome, de extensão nem de lista de palavras."""
    alvo = raiz / ARQUIVO_PARAMETROS
    try:
        if alvo.exists() and os.path.samefile(arquivo, alvo):
            return True
    except OSError:
        pass
    try:
        j = json.loads(conteudo)  # bytes: aceita UTF-8 (com ou sem BOM), UTF-16 e UTF-32
    except ValueError:
        return False
    return isinstance(j, dict) and CHAVE_MARCA in j


def cmd_selar(a):
    raiz = RAIZ
    if a.tipo not in TIPOS:
        sys.exit(f"ERRO: tipo '{a.tipo}' invalido. Use um de: {', '.join(sorted(TIPOS))}")
    # Os bytes de cada arquivo são lidos UMA vez, aqui. Pré-selo, hash e compromisso usam estes mesmos bytes.
    itens = []
    for arq in a.arquivos:
        p = Path(arq)
        if not p.is_file():
            sys.exit(f"ERRO: arquivo nao encontrado: {arq}")
        conteudo = p.read_bytes()
        itens.append((p, conteudo, eh_arquivo_de_parametros(raiz, p, conteudo)))
    # Antes de criar qualquer pasta, nonce, registro ou linha de log: tudo ou nada.
    if a.tipo != TIPO_PARAMETROS:
        for p, _, eh in itens:
            if eh:
                sys.exit(f"RECUSADO: {p.name} e um arquivo de parametros; so se sela com --tipo parametros "
                         "(que roda o validador --pre-selo). Nada foi selado.")
    else:
        for p, conteudo, _ in itens:
            ok, resumo = pre_selo_parametros(raiz, conteudo)
            if not ok:
                sys.exit("RECUSADO: o arquivo de parametros nao passou em 'validar_parametros.py --pre-selo'. "
                         "Nada foi selado.\n" + resumo)
            if p.read_bytes() != conteudo:
                sys.exit(f"RECUSADO: {p.name} mudou no disco durante o pre-selo; o que foi validado nao e o que esta no arquivo. "
                         "Nada foi selado.")
    dir_selos = raiz / "selos"
    dir_selos.mkdir(exist_ok=True)
    log = dir_selos / "LOG.jsonl"
    dn = Path(a.dir_nonce).expanduser().resolve() if a.dir_nonce else dir_nonce_padrao(raiz).resolve()
    try:
        dn.relative_to(raiz)
        sys.exit("ERRO: o diretorio do nonce fica dentro do repositorio. O nonce tem de ficar fora dele.")
    except ValueError:
        pass
    dn.mkdir(parents=True, exist_ok=True)
    os.chmod(dn, 0o700)
    tem_ots = (not a.sem_ots) and shutil.which("ots") is not None
    saida = []
    for p, conteudo, _ in itens:
        sha = sha256_bytes(conteudo)
        nonce = secrets.token_bytes(32)
        compromisso = sha256_bytes(nonce + conteudo)
        agora = datetime.now(timezone.utc)
        sid = agora.strftime("%Y%m%dT%H%M%S%fZ") + "-" + sha[:8]
        rel, dentro = caminho_relativo(p, raiz)
        nonce_arq = dn / f"{sid}.nonce"
        fd = os.open(nonce_arq, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(nonce.hex() + "\n")
        reg = {
            "id": sid, "data_utc": agora.isoformat(), "tipo": a.tipo, "rotulo": a.rotulo or "",
            "arquivo": rel, "arquivo_no_repositorio": dentro, "bytes": len(conteudo),
            "sha256": sha, "compromisso_sha256_nonce_mais_conteudo": compromisso,
            "nonce_id": sid, "anterior": ultima_linha_hash(log),
        }
        reg_arq = dir_selos / f"{sid}.json"
        reg_arq.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        with open(log, "ab") as f:
            f.write(json.dumps(reg, ensure_ascii=False, sort_keys=True).encode("utf-8") + b"\n")
        ots = "pendente: cliente 'ots' ausente (pip install opentimestamps-client, do PyPI)"
        if a.sem_ots:
            ots = "pulado (--sem-ots)"
        elif tem_ots:
            r = subprocess.run(["ots", "stamp", str(reg_arq)], capture_output=True, text=True)
            ots = f"recibo {reg_arq.name}.ots" if r.returncode == 0 else f"falhou: {r.stderr.strip()[:200]}"
        saida.append({"id": sid, "arquivo": rel, "tipo": a.tipo, "sha256": sha,
                      "compromisso": compromisso, "registro": f"selos/{sid}.json",
                      "nonce_guardado_fora_do_repositorio": True, "opentimestamps": ots})
    print(json.dumps({"selados": saida}, ensure_ascii=False, indent=2))


def cmd_verificar(a):
    raiz = RAIZ
    log = raiz / "selos" / "LOG.jsonl"
    if not log.exists():
        print(json.dumps({"log": "inexistente", "selos": 0}))
        return
    anterior, problemas, itens = ZERO, [], []
    for n, linha in enumerate(log.read_bytes().splitlines(), 1):
        reg = json.loads(linha)
        if reg.get("anterior") != anterior:
            problemas.append(f"linha {n}: cadeia quebrada (anterior nao confere)")
        anterior = sha256_bytes(linha)
        estado = "fora do repositorio (nao conferido)"
        if reg.get("arquivo_no_repositorio"):
            p = raiz / reg["arquivo"]
            if not p.exists():
                estado = "arquivo ausente"
            elif sha256_arquivo(p) == reg["sha256"]:
                estado = "confere"
            else:
                estado = "ALTERADO depois do selo"
        ots_arq = raiz / "selos" / f"{reg['id']}.json.ots"
        itens.append({"id": reg["id"], "tipo": reg["tipo"], "arquivo": reg["arquivo"],
                      "estado": estado, "ots": "recibo presente" if ots_arq.exists() else "sem recibo"})
    print(json.dumps({"selos": len(itens), "cadeia": "integra" if not problemas else "QUEBRADA",
                      "problemas": problemas, "itens": itens}, ensure_ascii=False, indent=2))
    if problemas:
        sys.exit(1)


def cmd_conferir(a):
    raiz = RAIZ
    reg = json.loads((raiz / "selos" / f"{a.id}.json").read_text(encoding="utf-8"))
    nonce = bytes.fromhex(Path(a.nonce).read_text().strip())
    conteudo = Path(a.arquivo).read_bytes()
    ok_sha = sha256_bytes(conteudo) == reg["sha256"]
    ok_comp = sha256_bytes(nonce + conteudo) == reg["compromisso_sha256_nonce_mais_conteudo"]
    print(json.dumps({"id": a.id, "sha256_confere": ok_sha, "compromisso_confere": ok_comp}))
    if not (ok_sha and ok_comp):
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("selar")
    s.add_argument("arquivos", nargs="+")
    s.add_argument("--tipo", required=True)
    s.add_argument("--rotulo")
    s.add_argument("--dir-nonce")
    s.add_argument("--sem-ots", action="store_true")
    sub.add_parser("verificar")
    c = sub.add_parser("conferir-compromisso")
    c.add_argument("id")
    c.add_argument("--arquivo", required=True)
    c.add_argument("--nonce", required=True)
    a = ap.parse_args()
    {"selar": cmd_selar, "verificar": cmd_verificar, "conferir-compromisso": cmd_conferir}[a.cmd](a)


if __name__ == "__main__":
    main()
