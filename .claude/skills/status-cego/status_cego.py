#!/usr/bin/env python3
"""Painel de saúde do Porteiro, cego por construção.

Lê o log JSONL do daemon e devolve só métricas de saúde: ciclos, lacunas, cadeia de hash,
selo antes do alvo, assinatura drand, health tests e taxa de bits.

Trava de cegamento (não é opção, não tem flag para desligar):
  1. Só os campos da lista CAMPOS_SAUDE são lidos de cada linha. Os demais (condição, braço,
     chamada, direção, alvo, contagem de uns, desvio, bits) são descartados sem ser lidos.
  2. Nenhuma métrica é calculada por ciclo, por braço ou por condição. Só há agregados.
  3. Antes de imprimir, a saída passa por uma checagem de termos proibidos. Se algum aparecer,
     o script aborta sem imprimir nada.

Uso: status_cego.py LOG.jsonl [--cadencia-s 60] [--janela-h 24]
"""
import argparse, hashlib, json, sys
from datetime import datetime, timedelta, timezone

CAMPOS_SAUDE = {
    "ciclo", "ts_inicio", "ts_selo", "ts_alvo_previsto", "anterior",
    "assinatura_r0_ok", "health_repeticao_ok", "health_proporcao_ok",
    "bits", "duracao_s", "valido", "motivo_invalido",
}
PROIBIDOS = ("z", "zscore", "z_score", "desvio", "epsilon", "eps", "acerto", "alvo_bit", "condicao",
             "braco", "chamada", "direcao", "uns", "soma", "placar", "pedido", "pergunta",
             "silencio", "prng", "injec", "semente", "p_valor", "pvalor")


def parse_ts(s):
    if s is None:
        return None
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def checar_saida(obj):
    """Aborta se alguma chave da saída contiver um termo proibido."""
    def chaves(o):
        if isinstance(o, dict):
            for k, v in o.items():
                yield str(k).lower()
                yield from chaves(v)
        elif isinstance(o, list):
            for v in o:
                yield from chaves(v)
    for k in chaves(obj):
        partes = k.replace("-", "_").split("_")
        for t in PROIBIDOS:
            if t in partes or k.startswith(t):
                sys.exit(f"ABORTADO: a saida conteria o campo proibido '{k}'. Nada foi impresso.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("log")
    ap.add_argument("--cadencia-s", type=float, default=60.0)
    ap.add_argument("--janela-h", type=float, default=24.0)
    a = ap.parse_args()

    linhas_brutas = open(a.log, "rb").read().splitlines()
    regs, anterior, quebras, invalidas_json = [], None, 0, 0
    for linha in linhas_brutas:
        try:
            j = json.loads(linha)
        except ValueError:
            invalidas_json += 1
            continue
        r = {k: j[k] for k in CAMPOS_SAUDE if k in j}   # whitelist: o resto nunca é lido
        if anterior is not None and r.get("anterior") is not None and r["anterior"] != anterior:
            quebras += 1
        anterior = hashlib.sha256(linha).hexdigest()
        regs.append(r)

    agora = datetime.now(timezone.utc)
    ts = [parse_ts(r.get("ts_inicio")) for r in regs]
    ts_validos = [t for t in ts if t]
    ciclos = sorted(r["ciclo"] for r in regs if isinstance(r.get("ciclo"), int))
    faltando = (ciclos[-1] - ciclos[0] + 1 - len(set(ciclos))) if ciclos else 0
    lacunas_tempo = sum(1 for x, y in zip(ts_validos, ts_validos[1:])
                        if (y - x).total_seconds() > 2 * a.cadencia_s)
    selo_tarde = sum(1 for r in regs
                     if parse_ts(r.get("ts_selo")) and parse_ts(r.get("ts_alvo_previsto"))
                     and parse_ts(r["ts_selo"]) >= parse_ts(r["ts_alvo_previsto"]))
    sem_selo = sum(1 for r in regs if not r.get("ts_selo"))
    assin_falha = sum(1 for r in regs if r.get("assinatura_r0_ok") is False)
    rep_falha = sum(1 for r in regs if r.get("health_repeticao_ok") is False)
    prop_falha = sum(1 for r in regs if r.get("health_proporcao_ok") is False)
    invalidos = sum(1 for r in regs if r.get("valido") is False)
    bits = sum(r.get("bits", 0) for r in regs if isinstance(r.get("bits"), (int, float)))
    dur = sum(r.get("duracao_s", 0) for r in regs if isinstance(r.get("duracao_s"), (int, float)))
    janela = agora - timedelta(hours=a.janela_h)
    na_janela = sum(1 for t in ts_validos if t >= janela)
    esperado_janela = int(a.janela_h * 3600 / a.cadencia_s)
    ultimo = max(ts_validos) if ts_validos else None
    motivos = {}
    for r in regs:
        if r.get("valido") is False:
            m = str(r.get("motivo_invalido", "sem motivo"))[:60]
            motivos[m] = motivos.get(m, 0) + 1

    saida = {
        "gerado_em_utc": agora.isoformat(timespec="seconds"),
        "ciclos_no_log": len(regs),
        "linhas_ilegiveis": invalidas_json,
        "ultimo_ciclo_utc": ultimo.isoformat(timespec="seconds") if ultimo else None,
        "minutos_desde_ultimo_ciclo": round((agora - ultimo).total_seconds() / 60, 1) if ultimo else None,
        f"ciclos_ultimas_{int(a.janela_h)}h": na_janela,
        f"ciclos_esperados_{int(a.janela_h)}h": esperado_janela,
        "numeros_de_ciclo_faltando": faltando,
        "lacunas_de_tempo": lacunas_tempo,
        "cadeia_de_hash": "integra" if quebras == 0 else f"QUEBRADA em {quebras} ponto(s)",
        "selos_atrasados": selo_tarde,
        "ciclos_sem_selo": sem_selo,
        "assinaturas_r0_com_falha": assin_falha,
        "health_repeticao_falhas": rep_falha,
        "health_proporcao_falhas": prop_falha,
        "blocos_invalidos": invalidos,
        "motivos_invalidos": motivos,
        "taxa_media_bits_por_s": round(bits / dur, 1) if dur else None,
    }
    checar_saida(saida)
    print(json.dumps(saida, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
