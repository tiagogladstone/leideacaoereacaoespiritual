#!/usr/bin/env python3
"""Ensaio da /abrir-lacre com dados simulados (T-070).

Monta um projeto descartável num diretório temporário (com espaço e colchete no caminho),
sela o manifesto com o selar.py e confere:
  1. manifesto não selado → recusa;
  2. semente errada → recusa, e o lacre continua fechado;
  3. modo olhada → recusa;
  4. primeira abertura válida → roda o script congelado uma vez;
  5. segunda abertura → recusa ("já foi aberto");
  6. script alterado depois do selo → recusa (num segundo experimento).
Sai com 0 se tudo passar.
"""
import hashlib, json, os, subprocess, sys, tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ABRIR = AQUI / "abrir_lacre.py"
SELAR = AQUI.parent / "selar" / "selar.py"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rodar(args, raiz, env):
    return subprocess.run([sys.executable, *map(str, args)], cwd=raiz, capture_output=True, text=True, env=env)


def montar(raiz, fora, nome):
    (raiz / "exp").mkdir(exist_ok=True)
    script = raiz / "exp" / f"analise-{nome}.py"
    script.write_text(
        "import sys,json,pathlib\n"
        "a=dict(zip(sys.argv[1::2],sys.argv[2::2]))\n"
        "s=pathlib.Path(a['--saida'])\n"
        "n=len(pathlib.Path(a['--log']).read_text().splitlines())\n"
        "(s/'resultado.json').write_text(json.dumps({'ciclos':n}))\n", encoding="utf-8")
    (raiz / "exp" / f"param-{nome}.json").write_text('{"alfa": 0.005}', encoding="utf-8")
    (raiz / "exp" / f"prereg-{nome}.md").write_text("pre-registro simulado", encoding="utf-8")
    (raiz / "exp" / f"log-{nome}.jsonl").write_text('{"ciclo":1}\n{"ciclo":2}\n', encoding="utf-8")
    sem, cha = fora / f"semente-{nome}.bin", fora / f"chave-{nome}.bin"
    sem.write_bytes(os.urandom(32))
    cha.write_bytes(os.urandom(32))
    man = {"experimento": nome, "log": f"exp/log-{nome}.jsonl",
           "script_analise": f"exp/analise-{nome}.py", "sha256_script_analise": sha(script),
           "parametros": f"exp/param-{nome}.json", "sha256_parametros": sha(raiz / "exp" / f"param-{nome}.json"),
           "preregistro": f"exp/prereg-{nome}.md", "sha256_preregistro": sha(raiz / "exp" / f"prereg-{nome}.md"),
           "sha256_semente": sha(sem), "sha256_chave_injecao": sha(cha),
           "comando": ["python3", "{script}", "--log", "{log}", "--parametros", "{parametros}",
                       "--semente", "{semente}", "--chave-injecao", "{chave}", "--saida", "{saida}"],
           "dir_resultado": f"resultados/{nome}"}
    mp = raiz / "exp" / f"manifesto-{nome}.json"
    mp.write_text(json.dumps(man, indent=2), encoding="utf-8")
    return mp, sem, cha, script


def main():
    falhas = []
    with tempfile.TemporaryDirectory() as d:
        raiz = Path(d) / "projeto com espaco [00]"
        fora = Path(d) / "pendrive"
        raiz.mkdir()
        fora.mkdir()
        (raiz / "CLAUDE.md").write_text("teste")
        subprocess.run(["git", "init", "-q"], cwd=raiz)
        env = dict(os.environ, SELAR_DIR_NONCE=str(Path(d) / "nonces"))

        mp, sem, cha, _ = montar(raiz, fora, "exp1")
        base = [ABRIR, "--manifesto", mp, "--chave-injecao", cha]

        r = rodar(base + ["--semente", sem], raiz, env)
        if r.returncode != 2 or "nao esta selado" not in r.stdout:
            falhas.append("1: aceitou manifesto nao selado")

        rodar([SELAR, "selar", mp, "--tipo", "manifesto-lacre", "--sem-ots"], raiz, env)

        errada = fora / "errada.bin"
        errada.write_bytes(os.urandom(32))
        r = rodar(base + ["--semente", errada], raiz, env)
        if r.returncode != 2 or "nao confere" not in r.stdout:
            falhas.append("2: aceitou semente errada")
        if (raiz / "resultados" / "exp1" / "ABERTURA.json").exists():
            falhas.append("2: recusa com semente errada consumiu o lacre")

        r = rodar(base + ["--semente", sem, "--modo", "olhada"], raiz, env)
        if r.returncode != 2 or "olhada" not in r.stdout:
            falhas.append("3: aceitou modo olhada")

        r = rodar(base + ["--semente", sem], raiz, env)
        res = raiz / "resultados" / "exp1" / "resultado.json"
        if r.returncode != 0 or not res.exists():
            falhas.append(f"4: primeira abertura falhou: {r.stdout[-300:]} {r.stderr[-300:]}")

        r = rodar(base + ["--semente", sem], raiz, env)
        if r.returncode != 2 or "ja foi aberto" not in r.stdout:
            falhas.append("5: aceitou segunda abertura")

        mp2, sem2, cha2, script2 = montar(raiz, fora, "exp2")
        rodar([SELAR, "selar", mp2, "--tipo", "manifesto-lacre", "--sem-ots"], raiz, env)
        script2.write_text(script2.read_text() + "\n# mexida depois do selo\n")
        r = rodar([ABRIR, "--manifesto", mp2, "--semente", sem2, "--chave-injecao", cha2], raiz, env)
        if r.returncode != 2 or "ALTERADO" not in r.stdout:
            falhas.append("6: aceitou script alterado depois do selo")

    if falhas:
        print("FALHOU:\n- " + "\n- ".join(falhas))
        sys.exit(1)
    print("PASSOU: 6 de 6 (nao selado, semente errada, olhada, abertura unica, segunda abertura recusada, script alterado).")


if __name__ == "__main__":
    main()
