#!/usr/bin/env python3
"""Ensaio da /abrir-lacre com dados simulados (T-070), no desenho da trava de tempo (§7.1).

Monta um projeto descartável num diretório temporário (com espaço e colchete no caminho),
sela o manifesto com o selar.py e confere:
  1. manifesto não selado → recusa;
  2. assinatura de outra rodada → recusa, e o lacre continua fechado;
  3. assinatura corrompida (randomness diferente de SHA-256(signature)) → recusa;
  4. antes do horário de R_fim → recusa, e o lacre continua fechado (num segundo experimento);
  5. primeira abertura válida → roda o script congelado uma vez, com a assinatura de R_fim;
  6. segunda abertura → recusa ("já foi aberto");
  7. script alterado depois do selo → recusa (num terceiro experimento).
A assinatura é fabricada: a verificação BLS fica no comando congelado (T-156), não neste script.
Sai com 0 se tudo passar.
"""
import hashlib, json, os, subprocess, sys, tempfile, time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ABRIR = AQUI / "abrir_lacre.py"
SELAR = AQUI.parent / "selar" / "selar.py"
GENESE, PERIODO = 1692803367, 3
CADEIA = "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rodar(args, raiz, env):
    return subprocess.run([sys.executable, *map(str, args)], cwd=raiz, capture_output=True, text=True, env=env)


def beacon(arq, rodada, corromper=False):
    sig = os.urandom(48)
    rand = hashlib.sha256(sig).hexdigest()
    if corromper:
        rand = hashlib.sha256(sig + b"x").hexdigest()
    arq.write_text(json.dumps({"round": rodada, "randomness": rand, "signature": sig.hex()}), encoding="utf-8")
    return arq


def montar(raiz, nome, r_fim):
    (raiz / "exp").mkdir(exist_ok=True)
    script = raiz / "exp" / f"analise-{nome}.py"
    script.write_text(
        "import sys,json,pathlib\n"
        "a=dict(zip(sys.argv[1::2],sys.argv[2::2]))\n"
        "s=pathlib.Path(a['--saida'])\n"
        "n=len(pathlib.Path(a['--log']).read_text().splitlines())\n"
        "b=json.loads(pathlib.Path(a['--assinatura']).read_text())\n"
        "(s/'resultado.json').write_text(json.dumps({'ciclos':n,'rodada':int(a['--rodada']),'round':b['round']}))\n",
        encoding="utf-8")
    param = raiz / "exp" / f"param-{nome}.json"
    param.write_text(json.dumps({"alfa": 0.005, "trava_de_tempo": {
        "cadeia": CADEIA, "genese_unix": GENESE, "periodo_s": PERIODO, "rodada_liberacao": r_fim}}), encoding="utf-8")
    (raiz / "exp" / f"prereg-{nome}.md").write_text("pre-registro simulado", encoding="utf-8")
    (raiz / "exp" / f"log-{nome}.jsonl").write_text('{"ciclo":1}\n{"ciclo":2}\n', encoding="utf-8")
    man = {"experimento": nome, "log": f"exp/log-{nome}.jsonl",
           "script_analise": f"exp/analise-{nome}.py", "sha256_script_analise": sha(script),
           "parametros": f"exp/param-{nome}.json", "sha256_parametros": sha(param),
           "preregistro": f"exp/prereg-{nome}.md", "sha256_preregistro": sha(raiz / "exp" / f"prereg-{nome}.md"),
           "comando": ["python3", "{script}", "--log", "{log}", "--parametros", "{parametros}",
                       "--assinatura", "{assinatura}", "--rodada", "{rodada}", "--saida", "{saida}"],
           "dir_resultado": f"resultados/{nome}"}
    mp = raiz / "exp" / f"manifesto-{nome}.json"
    mp.write_text(json.dumps(man, indent=2), encoding="utf-8")
    return mp, script


def main():
    falhas = []
    r_passada = 1000
    r_futura = int((time.time() - GENESE) / PERIODO) + 1 + 10 ** 6
    with tempfile.TemporaryDirectory() as d:
        raiz = Path(d) / "projeto com espaco [00]"
        fora = Path(d) / "baixados"
        raiz.mkdir()
        fora.mkdir()
        (raiz / "CLAUDE.md").write_text("teste")
        subprocess.run(["git", "init", "-q"], cwd=raiz)
        env = dict(os.environ, SELAR_DIR_NONCE=str(Path(d) / "nonces"))

        mp, _ = montar(raiz, "exp1", r_passada)
        boa = beacon(fora / "r-fim.json", r_passada)
        base = [ABRIR, "--manifesto", mp, "--assinatura"]

        r = rodar(base + [boa], raiz, env)
        if r.returncode != 2 or "nao esta selado" not in r.stdout:
            falhas.append("1: aceitou manifesto nao selado")

        rodar([SELAR, "selar", mp, "--tipo", "manifesto-lacre", "--sem-ots"], raiz, env)

        r = rodar(base + [beacon(fora / "outra.json", r_passada + 1)], raiz, env)
        if r.returncode != 2 or "nao de R_fim" not in r.stdout:
            falhas.append("2: aceitou assinatura de outra rodada")
        if (raiz / "resultados" / "exp1" / "ABERTURA.json").exists():
            falhas.append("2: recusa com assinatura de outra rodada consumiu o lacre")

        r = rodar(base + [beacon(fora / "corrompida.json", r_passada, corromper=True)], raiz, env)
        if r.returncode != 2 or "nao confere" not in r.stdout:
            falhas.append("3: aceitou assinatura corrompida")

        mp3, _ = montar(raiz, "exp3", r_futura)
        rodar([SELAR, "selar", mp3, "--tipo", "manifesto-lacre", "--sem-ots"], raiz, env)
        r = rodar([ABRIR, "--manifesto", mp3, "--assinatura", beacon(fora / "futura.json", r_futura)], raiz, env)
        if r.returncode != 2 or "ainda nao saiu" not in r.stdout:
            falhas.append("4: abriu antes do horario de R_fim")
        if (raiz / "resultados" / "exp3" / "ABERTURA.json").exists():
            falhas.append("4: recusa antes de R_fim consumiu o lacre")

        r = rodar(base + [boa], raiz, env)
        res = raiz / "resultados" / "exp1" / "resultado.json"
        if r.returncode != 0 or not res.exists():
            falhas.append(f"5: primeira abertura falhou: {r.stdout[-300:]} {r.stderr[-300:]}")
        else:
            out = json.loads(res.read_text())
            if out.get("rodada") != r_passada or out.get("round") != r_passada:
                falhas.append("5: o comando congelado nao recebeu a assinatura de R_fim")

        r = rodar(base + [boa], raiz, env)
        if r.returncode != 2 or "ja foi aberto" not in r.stdout:
            falhas.append("6: aceitou segunda abertura")

        mp2, script2 = montar(raiz, "exp2", r_passada)
        rodar([SELAR, "selar", mp2, "--tipo", "manifesto-lacre", "--sem-ots"], raiz, env)
        script2.write_text(script2.read_text() + "\n# mexida depois do selo\n")
        r = rodar([ABRIR, "--manifesto", mp2, "--assinatura", boa], raiz, env)
        if r.returncode != 2 or "ALTERADO" not in r.stdout:
            falhas.append("7: aceitou script alterado depois do selo")

    if falhas:
        print("FALHOU:\n- " + "\n- ".join(falhas))
        sys.exit(1)
    print("PASSOU: 7 de 7 (nao selado, outra rodada, assinatura corrompida, antes de R_fim, "
          "abertura unica com a assinatura, segunda abertura recusada, script alterado).")


if __name__ == "__main__":
    main()
