#!/usr/bin/env python3
"""Teste automatizado do cegamento do status_cego.py (T-069).

Gera um log sintético que contém, de propósito, os campos sensíveis (condição, direção,
chamada, contagem de uns, Z parcial, alvo) e confere que:
  1. a saída não contém nenhum desses campos nem seus valores;
  2. a saída só tem agregados (nenhuma lista por ciclo);
  3. a checagem final aborta se uma chave proibida aparecer na saída.
Sai com código 0 se tudo passar e 1 se algo falhar.
"""
import hashlib, importlib.util, json, random, re, subprocess, sys, tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SCRIPT = AQUI / "status_cego.py"


def gerar_log(caminho):
    random.seed(7)
    t0 = datetime.now(timezone.utc) - timedelta(hours=30)
    ant = "0" * 64
    with open(caminho, "wb") as out:
        for c in range(1800):
            if c in (500, 501, 502):
                continue
            ts = t0 + timedelta(seconds=60 * c)
            r = {"ciclo": c, "ts_inicio": ts.isoformat(), "ts_selo": (ts + timedelta(seconds=25)).isoformat(),
                 "ts_alvo_previsto": (ts + timedelta(seconds=60)).isoformat(), "anterior": ant,
                 "assinatura_r0_ok": True, "health_repeticao_ok": True, "health_proporcao_ok": True,
                 "bits": 10 ** 6, "duracao_s": 21.0, "valido": True,
                 "condicao": random.choice(["PEDIDO", "PERGUNTA", "SILENCIO", "PRNG"]),
                 "direcao": random.choice([1, -1]), "chamada": "TEXTO-DA-CHAMADA",
                 "uns": 500000 + random.randint(-1000, 1000), "z_parcial": 9.87654, "alvo": 1}
            linha = json.dumps(r).encode()
            out.write(linha + b"\n")
            ant = hashlib.sha256(linha).hexdigest()


def main():
    falhas = []
    with tempfile.TemporaryDirectory() as d:
        log = Path(d) / "log.jsonl"
        gerar_log(log)
        r = subprocess.run([sys.executable, str(SCRIPT), str(log)], capture_output=True, text=True)
        if r.returncode != 0:
            falhas.append(f"status_cego.py saiu com erro: {r.stderr.strip()}")
        s = r.stdout
        for termo in ["condicao", "direcao", "chamada", "TEXTO-DA-CHAMADA", "z_parcial", "9.87654",
                      "PEDIDO", "PERGUNTA", "SILENCIO", "PRNG", "\"uns\"", "\"alvo\""]:
            if termo in s:
                falhas.append(f"termo sensivel na saida: {termo}")
        try:
            dados = json.loads(s)
            if any(isinstance(v, list) for v in dados.values()):
                falhas.append("a saida tem lista (dado por ciclo)")
        except ValueError:
            falhas.append("saida nao e JSON")
    spec = importlib.util.spec_from_file_location("sc", SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for chave in ["z", "z_parcial", "desvio_medio", "acerto_por_braco", "condicao", "placar", "epsilon"]:
        try:
            m.checar_saida({"ok": 1, chave: 0})
            falhas.append(f"checagem final nao abortou para '{chave}'")
        except SystemExit:
            pass
    if falhas:
        print("FALHOU:\n- " + "\n- ".join(falhas))
        sys.exit(1)
    print("PASSOU: saida sem campo sensivel, so agregados, e a checagem final aborta nas chaves proibidas.")


if __name__ == "__main__":
    main()
