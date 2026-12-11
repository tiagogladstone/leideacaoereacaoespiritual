#!/usr/bin/env python3
"""Sela arquivos do projeto: SHA-256, compromisso com nonce, log encadeado e OpenTimestamps.

Uso:
  selar.py selar ARQUIVO [ARQUIVO ...] --tipo TIPO [--rotulo TEXTO] [--raiz DIR] [--dir-nonce DIR] [--sem-ots]
  selar.py verificar [--raiz DIR]
  selar.py conferir-compromisso ID --arquivo ARQUIVO --nonce ARQUIVO_NONCE [--raiz DIR]

Só usa a biblioteca padrão. Nunca imprime o conteúdo dos arquivos nem o nonce.
"""
import argparse, hashlib, json, os, secrets, shutil, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

TIPOS = {"pre-registro", "script-analise", "parametros", "banco-chamadas",
         "hash-semente", "hash-chave-injecao", "manifesto-lacre", "relatorio", "teste", "outro"}
ZERO = "0" * 64


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_arquivo(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def achar_raiz(inicio):
    p = Path(inicio).resolve()
    for c in [p, *p.parents]:
        if (c / "CLAUDE.md").exists() and (c / ".git").exists():
            return c
    return p


def caminho_relativo(arquivo, raiz):
    a = Path(arquivo).resolve()
    try:
        return str(a.relative_to(raiz)), True
    except ValueError:
        # Fora do repositório (ex.: semente num pendrive): grava só o nome, nunca o caminho absoluto.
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


def cmd_selar(a):
    raiz = Path(a.raiz).resolve() if a.raiz else achar_raiz(os.getcwd())
    if a.tipo not in TIPOS:
        sys.exit(f"ERRO: tipo '{a.tipo}' invalido. Use um de: {', '.join(sorted(TIPOS))}")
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
    for arq in a.arquivos:
        p = Path(arq)
        if not p.is_file():
            sys.exit(f"ERRO: arquivo nao encontrado: {arq}")
        conteudo = p.read_bytes()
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
    raiz = Path(a.raiz).resolve() if a.raiz else achar_raiz(os.getcwd())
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
    raiz = Path(a.raiz).resolve() if a.raiz else achar_raiz(os.getcwd())
    reg = json.loads((raiz / "selos" / f"{a.id}.json").read_text(encoding="utf-8"))
    nonce = bytes.fromhex(Path(a.nonce).read_text().strip())
    conteudo = Path(a.arquivo).read_bytes()
    ok_sha = sha256_bytes(conteudo) == reg["sha256"]
    ok_comp = sha256_bytes(nonce + conteudo) == reg["compromisso_sha256_nonce_mais_conteudo"]
    print(json.dumps({"id": a.id, "sha256_confere": ok_sha, "compromisso_confere": ok_comp}))
    if not (ok_sha and ok_comp):
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("selar")
    s.add_argument("arquivos", nargs="+")
    s.add_argument("--tipo", required=True)
    s.add_argument("--rotulo")
    s.add_argument("--raiz")
    s.add_argument("--dir-nonce")
    s.add_argument("--sem-ots", action="store_true")
    v = sub.add_parser("verificar")
    v.add_argument("--raiz")
    c = sub.add_parser("conferir-compromisso")
    c.add_argument("id")
    c.add_argument("--arquivo", required=True)
    c.add_argument("--nonce", required=True)
    c.add_argument("--raiz")
    a = ap.parse_args()
    {"selar": cmd_selar, "verificar": cmd_verificar, "conferir-compromisso": cmd_conferir}[a.cmd](a)


if __name__ == "__main__":
    main()
