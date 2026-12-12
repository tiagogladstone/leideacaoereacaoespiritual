#!/usr/bin/env python3
"""Testa o selar.py numa cópia temporária do repositório (nada é gravado no repositório real nem em ~/.selos-nonce).

Casos (todos "reprova" terminam sem pasta selos/ e sem nonce, salvo o 6 e o 11):
  1. config/parametros-porteiro.json com --tipo outro: RECUSADO (porta lateral fechada);
  2. cópia do arquivo de parâmetros com outro nome e --tipo relatorio: RECUSADO pelo conteúdo (chave de topo "_sobre");
  3. um arquivo comum junto do de parâmetros, --tipo outro: RECUSADO e nada selado (tudo ou nada);
  4. --tipo parametros com o arquivo real de hoje (itens propostos): RECUSADO pelo --pre-selo do validador real;
  5. --tipo parametros sem o validador na raiz: RECUSADO;
  6. arquivo comum com --tipo outro: selado, uma linha no LOG, nonce fora da raiz, e o verificar sai com 0;
  7. o arquivo de parâmetros em UTF-16 e em UTF-8 com BOM, com --tipo outro: RECUSADO (a marca não depende da codificação);
  8. config/parametros-porteiro.json SEM "_sobre" (só o caminho o marca), por hardlink com outro nome, --tipo outro: RECUSADO;
  9. arquivo trocado no disco entre o validador e o hash: RECUSADO, nada selado;
 10. validador que altera o arquivo que recebeu: RECUSADO, nada selado;
 11. caminho correto (validador de teste que aprova): selado com --tipo parametros, e o SHA-256 do LOG é o dos
     mesmos bytes que o validador recebeu;
 12. validador de teste que reprova: RECUSADO, nada selado;
 13. --raiz não existe mais (rodada 6): erro de uso, nada selado;
 14. raiz falsa pelo diretório de trabalho: o selar.py da raiz com o validador real, rodado de dentro de uma raiz montada
     com um validador que aprova tudo, usa o validador da PRÓPRIA raiz e recusa; nada selado em nenhuma das duas.
A raiz não é argumento: o selar.py usa sempre a raiz onde está (três pastas acima). Por isso cada raiz temporária recebe
uma cópia da skill em .claude/skills/selar/, e é essa cópia que roda. O validador dos casos 9 a 12 é um programa de teste
posto na raiz temporária (config/validar_parametros.py); o validador real só entra nos casos 4, 5 e 14. Sai com 0 se
todos se comportarem como esperado. Só biblioteca padrão.
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SELAR = AQUI / "selar.py"
RAIZ_REAL = AQUI.parents[2]
COPIAR = ["config/parametros-porteiro.json", "config/validar_parametros.py", "config/travas-historico.jsonl",
          "analises/poder/regra_decisao_f1.py", "analises/poder/regra_decisao_f1.saida.txt"]
SKILL_REL = Path(".claude") / "skills" / "selar" / "selar.py"


def copiar_skill(raiz):
    """O selar.py usa a raiz onde está: cada raiz temporária recebe a própria cópia."""
    destino = raiz / SKILL_REL
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SELAR, destino)
    return destino

VALIDADOR_TESTE = '''import hashlib, os, sys
from pathlib import Path
arq = Path(sys.argv[-1])
modo = os.environ.get("FAKE_MODO", "")
Path(os.environ["FAKE_REGISTRO"]).write_text(hashlib.sha256(arq.read_bytes()).hexdigest())
if modo == "trocar_origem":
    (Path(__file__).parent / "parametros-porteiro.json").write_bytes(b'{"_sobre": {}, "trocado": true}\\n')
if modo == "mutar_copia":
    arq.write_bytes(arq.read_bytes() + b" ")
if modo == "reprovar":
    print("REPROVADO: 1 erro(s)")
    sys.exit(1)
sys.exit(0)
'''
CONFIG_TESTE = {"_sobre": {"experimento": "teste do selar"}, "versao": "teste", "calendario_datas": {"inicio_coleta_unix": 1900000000}}


def montar(base, com_validador=True):
    raiz = base / "repo"
    (raiz / ".git").mkdir(parents=True)
    (raiz / "CLAUDE.md").write_text("teste\n", encoding="utf-8")
    for rel in COPIAR:
        if not com_validador and rel.endswith("validar_parametros.py"):
            continue
        destino = raiz / rel
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RAIZ_REAL / rel, destino)
    copiar_skill(raiz)
    return raiz


def montar_teste(base, config_bytes=None):
    """Raiz temporária com validador de teste e config de teste (que passa no pré-selo do validador de teste)."""
    raiz = base / "repo"
    (raiz / ".git").mkdir(parents=True)
    (raiz / "config").mkdir()
    (raiz / "CLAUDE.md").write_text("teste\n", encoding="utf-8")
    (raiz / "config" / "validar_parametros.py").write_text(VALIDADOR_TESTE, encoding="utf-8")
    cfg = raiz / "config" / "parametros-porteiro.json"
    cfg.write_bytes(config_bytes if config_bytes is not None else (json.dumps(CONFIG_TESTE, indent=1) + "\n").encode())
    copiar_skill(raiz)
    return raiz


def selar(raiz, nonce, *args, env=None, cwd=None):
    return subprocess.run([sys.executable, str(raiz / SKILL_REL), "selar", *args, "--dir-nonce", str(nonce), "--sem-ots"],
                          cwd=cwd or raiz, capture_output=True, text=True, env=env)


def verificar(raiz):
    return subprocess.run([sys.executable, str(raiz / SKILL_REL), "verificar"], cwd=raiz, capture_output=True, text=True)


def nada_gravado(raiz, nonce):
    return not (raiz / "selos").exists() and not Path(nonce).exists()


def main():
    falhas, total = [], 0

    def conferir(nome, ok, detalhe=""):
        nonlocal total
        total += 1
        print(("ok   " if ok else "FALHA") + f" {nome}")
        if not ok:
            falhas.append(f"{nome}: {detalhe}")

    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        raiz, nonce = montar(d), d / "nonce"
        par = raiz / "config" / "parametros-porteiro.json"
        comum = raiz / "nota.txt"
        comum.write_text("arquivo comum\n", encoding="utf-8")
        copia = raiz / "outro-nome.json"
        shutil.copy2(par, copia)

        r = selar(raiz, nonce, str(par), "--tipo", "outro")
        conferir("1 parametros com --tipo outro: recusado, sem selos/",
                 r.returncode != 0 and "RECUSADO" in r.stderr and nada_gravado(raiz, nonce), r.stderr[-300:])
        r = selar(raiz, nonce, str(copia), "--tipo", "relatorio")
        conferir("2 copia do arquivo de parametros com outro nome e --tipo relatorio: recusado pelo conteudo",
                 r.returncode != 0 and "RECUSADO" in r.stderr and nada_gravado(raiz, nonce), r.stderr[-300:])
        r = selar(raiz, nonce, str(comum), str(par), "--tipo", "outro")
        conferir("3 arquivo comum junto do de parametros: recusado e nada selado",
                 r.returncode != 0 and nada_gravado(raiz, nonce), r.stderr[-300:])
        r = selar(raiz, nonce, str(par), "--tipo", "parametros")
        conferir("4 --tipo parametros com itens propostos (validador real): recusado pelo --pre-selo, sem selos/",
                 r.returncode != 0 and "pre-selo" in r.stderr and "pré-selo: " in r.stderr and nada_gravado(raiz, nonce), r.stderr[-300:])

        raiz2 = montar(d / "sem-validador", com_validador=False)
        r = selar(raiz2, d / "nonce2", str(raiz2 / "config" / "parametros-porteiro.json"), "--tipo", "parametros")
        conferir("5 --tipo parametros sem o validador: recusado",
                 r.returncode != 0 and "validador ausente" in r.stderr and not (raiz2 / "selos").exists(), r.stderr[-300:])

        r = selar(raiz, nonce, str(comum), "--tipo", "outro")
        log = raiz / "selos" / "LOG.jsonl"
        linhas = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
        ok6 = r.returncode == 0 and len(linhas) == 1 and json.loads(linhas[0])["arquivo"] == "nota.txt" \
            and len(list(nonce.glob("*.nonce"))) == 1
        v = verificar(raiz)
        conferir("6 arquivo comum com --tipo outro: selado, uma linha no LOG, nonce fora da raiz, verificar sai com 0",
                 ok6 and v.returncode == 0, (r.stderr + v.stdout)[-300:])

        # 7. codificações que o json.loads(bytes) aceita
        base7 = d / "c7"
        raiz7 = montar_teste(base7)
        txt = json.dumps(CONFIG_TESTE)
        u16, bom = raiz7 / "u16.json", raiz7 / "bom.json"
        u16.write_bytes(txt.encode("utf-16"))
        bom.write_bytes(b"\xef\xbb\xbf" + txt.encode("utf-8"))
        r16 = selar(raiz7, base7 / "nonce", str(u16), "--tipo", "outro")
        rbom = selar(raiz7, base7 / "nonce", str(bom), "--tipo", "teste")
        conferir("7 parametros em UTF-16 e em UTF-8 com BOM, tipo outro/teste: recusados",
                 r16.returncode != 0 and rbom.returncode != 0 and "RECUSADO" in r16.stderr + rbom.stderr
                 and nada_gravado(raiz7, base7 / "nonce"), (r16.stderr + rbom.stderr)[-300:])

        # 8. config sem "_sobre": so o caminho (e o mesmo arquivo por hardlink) o marca
        base8 = d / "c8"
        raiz8 = montar_teste(base8, config_bytes=b'{"sem": "marca"}\n')
        elo = raiz8 / "elo.txt"
        os.link(raiz8 / "config" / "parametros-porteiro.json", elo)
        rc = selar(raiz8, base8 / "nonce", str(raiz8 / "config" / "parametros-porteiro.json"), "--tipo", "outro")
        re_ = selar(raiz8, base8 / "nonce", str(elo), "--tipo", "outro")
        conferir("8 config sem _sobre: recusado pelo caminho e, por hardlink com outro nome, pelo mesmo arquivo",
                 rc.returncode != 0 and re_.returncode != 0 and "RECUSADO" in rc.stderr + re_.stderr
                 and nada_gravado(raiz8, base8 / "nonce"), (rc.stderr + re_.stderr)[-300:])

        # 9. arquivo trocado entre o validador e o hash
        base9 = d / "c9"
        raiz9 = montar_teste(base9)
        reg9 = base9 / "registro-validador.txt"
        env9 = dict(os.environ, FAKE_MODO="trocar_origem", FAKE_REGISTRO=str(reg9))
        r = selar(raiz9, base9 / "nonce", str(raiz9 / "config" / "parametros-porteiro.json"), "--tipo", "parametros", env=env9)
        conferir("9 arquivo trocado no disco depois do validador: recusado, nada selado",
                 r.returncode != 0 and "mudou no disco" in r.stderr and nada_gravado(raiz9, base9 / "nonce"), r.stderr[-300:])

        # 10. validador que mexe no que recebeu
        base10 = d / "c10"
        raiz10 = montar_teste(base10)
        env10 = dict(os.environ, FAKE_MODO="mutar_copia", FAKE_REGISTRO=str(base10 / "registro.txt"))
        r = selar(raiz10, base10 / "nonce", str(raiz10 / "config" / "parametros-porteiro.json"), "--tipo", "parametros", env=env10)
        conferir("10 validador que altera o arquivo que recebeu: recusado, nada selado",
                 r.returncode != 0 and "alterou o arquivo" in r.stderr and nada_gravado(raiz10, base10 / "nonce"), r.stderr[-300:])

        # 11. caminho correto
        base11 = d / "c11"
        raiz11 = montar_teste(base11)
        reg11 = base11 / "registro-validador.txt"
        env11 = dict(os.environ, FAKE_MODO="", FAKE_REGISTRO=str(reg11))
        r = selar(raiz11, base11 / "nonce", str(raiz11 / "config" / "parametros-porteiro.json"), "--tipo", "parametros", env=env11)
        log11 = raiz11 / "selos" / "LOG.jsonl"
        linhas = log11.read_text(encoding="utf-8").splitlines() if log11.exists() else []
        sha_arquivo = hashlib.sha256((raiz11 / "config" / "parametros-porteiro.json").read_bytes()).hexdigest()
        reg = json.loads(linhas[0]) if len(linhas) == 1 else {}
        v = verificar(raiz11)
        conferir("11 caminho correto (--tipo parametros, validador de teste aprova): selado; sha256 do LOG = bytes que o validador recebeu",
                 r.returncode == 0 and reg.get("tipo") == "parametros" and reg.get("sha256") == sha_arquivo
                 and reg_ler(reg11) == sha_arquivo and v.returncode == 0 and len(list((base11 / "nonce").glob("*.nonce"))) == 1,
                 (r.stderr + v.stdout)[-300:])

        # 12. validador de teste reprova
        base12 = d / "c12"
        raiz12 = montar_teste(base12)
        env12 = dict(os.environ, FAKE_MODO="reprovar", FAKE_REGISTRO=str(base12 / "registro.txt"))
        r = selar(raiz12, base12 / "nonce", str(raiz12 / "config" / "parametros-porteiro.json"), "--tipo", "parametros", env=env12)
        conferir("12 validador que reprova: recusado, nada selado",
                 r.returncode != 0 and "RECUSADO" in r.stderr and nada_gravado(raiz12, base12 / "nonce"), r.stderr[-300:])

        # 13. --raiz saiu: argumento desconhecido, nada roda
        base13 = d / "c13"
        raiz13 = montar(base13)
        falsa13 = montar_teste(base13 / "falsa")
        r = subprocess.run([sys.executable, str(raiz13 / SKILL_REL), "selar", str(raiz13 / "config" / "parametros-porteiro.json"),
                            "--tipo", "parametros", "--raiz", str(falsa13), "--dir-nonce", str(base13 / "nonce"), "--sem-ots"],
                           cwd=raiz13, capture_output=True, text=True)
        conferir("13 --raiz nao existe mais: erro de uso (saida 2), nada selado em nenhuma raiz",
                 r.returncode == 2 and "unrecognized" in r.stderr and nada_gravado(raiz13, base13 / "nonce")
                 and not (falsa13 / "selos").exists(), r.stderr[-300:])

        # 14. raiz falsa pelo diretório de trabalho: o validador usado é o da raiz do script, não o do cwd
        base14 = d / "c14"
        raiz14 = montar(base14)
        falsa14 = montar_teste(base14 / "falsa")
        reg14 = base14 / "registro-validador-falso.txt"
        env14 = dict(os.environ, FAKE_MODO="", FAKE_REGISTRO=str(reg14))
        r = selar(raiz14, base14 / "nonce", str(falsa14 / "config" / "parametros-porteiro.json"), "--tipo", "parametros",
                  env=env14, cwd=falsa14)
        conferir("14 rodado de dentro de uma raiz montada (validador que aprova): usa o validador da propria raiz e recusa; nada selado",
                 r.returncode != 0 and "RECUSADO" in r.stderr and not reg14.exists() and nada_gravado(raiz14, base14 / "nonce")
                 and not (falsa14 / "selos").exists(), r.stderr[-300:])

    if falhas:
        print("FALHOU:\n- " + "\n- ".join(falhas))
        sys.exit(1)
    print(f"PASSOU: {total} de {total}.")


def reg_ler(p):
    try:
        return Path(p).read_text()
    except OSError:
        return None


if __name__ == "__main__":
    main()
