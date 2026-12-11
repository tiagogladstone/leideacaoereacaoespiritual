#!/usr/bin/env python3
"""Exame de admissão do analisador do Porteiro (Plano Mestre §3.8; T-064 e T-157).

O exame não conhece o formato dos dados. Ele chama dois comandos do pipeline:
  - simulador: gera um experimento sintético completo (N cheio, M ciclos primários)
      marcadores: {semente} {eps} {saida} {cenario}
      cenários (nomes de analises/poder/regra_decisao_f1.py): A_ideal (ruído calibrado),
      B_inflada_4x, C_chamada_2x, D_estalos, E_deriva_ar09, F_bug_alvo_pares
  - analisador: aplica a regra de decisão congelada e grava um JSON com
      "rejeita_nulo" (bool: zona Sucesso no teste final, Z_dec >= 2,576; a F1 não tem olhada) e "zona" ("Sucesso", "Fracasso",
      "Inconclusivo" ou "Invalido")
      marcadores: {dados} {saida_json}

Quatro partes, cada uma com o próprio critério:
  nulo        5.000 experimentos nulos no ruído calibrado. Passa se as rejeições caem no
              intervalo binomial exato de 99% em torno de N·alfa (13 a 39 com N = 5.000).
  estresse    os mesmos 5.000 nulos em cada cenário de estresse da variância. Só vale o
              teto unilateral (39 com N = 5.000): a V_dec é conservadora de propósito, e
              rejeitar menos que alfa nesses cenários não reprova.
  poder       100 conjuntos com eps = eps_base × √max(1, κ̂) (eps_base = 2,7e-5), injetados às
              cegas (nomes opacos; chave num diretório separado, lida só no fim). Passa se
              >= 95 cruzarem a fronteira final (rejeita_nulo).
  cobertura   100 conjuntos com eps = 1,5e-5 (a escala do critério de fracasso). Passa se
              no máximo 11 caírem na zona Fracasso.
Em todas as partes, o hash do analisador é conferido antes e depois; se mudar no meio, reprova.

Só usa a biblioteca padrão. Código de saída: 0 passou, 1 reprovou, 2 erro de uso.
"""
import argparse, hashlib, json, math, random, secrets, shlex, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

CENARIO_CALIBRADO = "A_ideal"
CENARIOS_ESTRESSE = ["B_inflada_4x", "C_chamada_2x", "D_estalos", "E_deriva_ar09", "F_bug_alvo_pares"]
ZONAS = {"Sucesso", "Fracasso", "Inconclusivo", "Invalido"}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def binom_pmf(i, n, p):
    if p <= 0:
        return 1.0 if i == 0 else 0.0
    if p >= 1:
        return 1.0 if i == n else 0.0
    return math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
                    + i * math.log(p) + (n - i) * math.log1p(-p))


def limite_inferior(n, p, cauda=0.005):
    """Menor lo com P(X < lo) <= cauda (binomial exata)."""
    acum, lo = 0.0, 0
    while lo <= n and acum + binom_pmf(lo, n, p) <= cauda:
        acum += binom_pmf(lo, n, p)
        lo += 1
    return lo


def teto(n, p, cauda=0.005):
    """Maior hi com P(X > hi) <= cauda (binomial exata). Teto unilateral."""
    acum, hi = 0.0, n
    while hi >= 0 and acum + binom_pmf(hi, n, p) <= cauda:
        acum += binom_pmf(hi, n, p)
        hi -= 1
    return hi


def intervalo_99(n, p):
    """Intervalo bilateral de 99%: 0,5% em cada cauda."""
    return limite_inferior(n, p), teto(n, p)


def rodar(modelo, **kw):
    cmd = [parte.format(**kw) for parte in shlex.split(modelo)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ERRO ao rodar {cmd[0]}: {r.stderr.strip()[:300]}")


def analisar(ana_cmd, dados, saida_json):
    rodar(ana_cmd, dados=str(dados), saida_json=str(saida_json))
    j = json.loads(Path(saida_json).read_text())
    if not isinstance(j.get("rejeita_nulo"), bool):
        sys.exit(f"ERRO: o analisador nao gravou o campo booleano 'rejeita_nulo' em {saida_json}")
    if j.get("zona") not in ZONAS:
        sys.exit(f"ERRO: o analisador nao gravou 'zona' valida ({', '.join(sorted(ZONAS))}) em {saida_json}")
    return j


def relatar(rel, caminho):
    rel["gerado_em_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    txt = json.dumps(rel, ensure_ascii=False, indent=2)
    if caminho:
        Path(caminho).parent.mkdir(parents=True, exist_ok=True)
        Path(caminho).write_text(txt + "\n", encoding="utf-8")
    print(txt)
    sys.exit(0 if rel["passou"] else 1)


def rodada_nula(a, cenario, d, rng):
    """N experimentos nulos num cenário; devolve rejeições e contagem por zona."""
    d.mkdir(parents=True, exist_ok=True)
    rej, zonas = 0, {z: 0 for z in sorted(ZONAS)}
    for i in range(a.n):
        dados, sj = d / f"{cenario}-{i:05d}.dat", d / f"{cenario}-{i:05d}.json"
        rodar(a.sim_cmd, semente=rng.getrandbits(63), eps=0, saida=str(dados), cenario=cenario)
        j = analisar(a.ana_cmd, dados, sj)
        rej += j["rejeita_nulo"]
        zonas[j["zona"]] += 1
    return rej, zonas


def semente_mestra(a):
    return random.Random(a.semente_mestra if a.semente_mestra is not None else secrets.randbits(64))


def cmd_nulo(a):
    sha0 = sha(a.analisador)
    rej, zonas = rodada_nula(a, CENARIO_CALIBRADO, Path(a.dir), semente_mestra(a))
    lo, hi = intervalo_99(a.n, a.alfa)
    mudou = sha(a.analisador) != sha0
    relatar({"exame": "nulo", "cenario": CENARIO_CALIBRADO, "n_experimentos": a.n, "alfa": a.alfa,
             "rejeicoes": rej, "taxa_observada": rej / a.n, "criterio": "intervalo bilateral 99%",
             "intervalo_aceito": [lo, hi], "zonas": zonas, "analisador_sha256": sha0,
             "analisador_mudou_no_meio": mudou, "passou": (lo <= rej <= hi) and not mudou}, a.relatorio)


def cmd_estresse(a):
    if "{cenario}" not in a.sim_cmd:
        sys.exit("ERRO: o comando do simulador precisa do marcador {cenario} para o estresse")
    sha0 = sha(a.analisador)
    rng = semente_mestra(a)
    lim = teto(a.n, a.alfa)
    cenarios = [c.strip() for c in a.cenarios.split(",") if c.strip()]
    res = {}
    for c in cenarios:
        rej, zonas = rodada_nula(a, c, Path(a.dir) / c, rng)
        res[c] = {"rejeicoes": rej, "taxa_observada": rej / a.n, "zonas": zonas, "passou": rej <= lim}
    mudou = sha(a.analisador) != sha0
    relatar({"exame": "estresse", "n_experimentos_por_cenario": a.n, "alfa": a.alfa,
             "criterio": "teto unilateral (cauda de 0,5%)", "teto_aceito": lim, "cenarios": res,
             "analisador_sha256": sha0, "analisador_mudou_no_meio": mudou,
             "passou": all(r["passou"] for r in res.values()) and not mudou}, a.relatorio)


def rodada_cega(a, eps, d, dk):
    """Gera a.n conjuntos com eps e a.n_iscas nulos, com nomes opacos e chave separada; analisa sem a chave."""
    d.mkdir(parents=True, exist_ok=True)
    dk.mkdir(parents=True, exist_ok=True)
    try:
        dk.resolve().relative_to(d.resolve())
        sys.exit("ERRO: o diretorio da chave nao pode ficar dentro do diretorio dos dados")
    except ValueError:
        pass
    itens = [True] * a.n + [False] * a.n_iscas
    random.SystemRandom().shuffle(itens)
    chave = {}
    for injetado in itens:
        nome = secrets.token_hex(8)
        chave[nome] = injetado
        rodar(a.sim_cmd, semente=secrets.randbits(63), eps=eps if injetado else 0,
              saida=str(d / f"{nome}.dat"), cenario=CENARIO_CALIBRADO)
    arq_chave = dk / "chave-exame.json"
    arq_chave.write_text(json.dumps(chave), encoding="utf-8")
    sha_chave = sha(arq_chave)
    del chave  # a analise roda sem a chave em memoria
    resultados = {p.stem: analisar(a.ana_cmd, p, d / f"{p.stem}.json") for p in sorted(d.glob("*.dat"))}
    if sha(arq_chave) != sha_chave:
        sys.exit("ERRO: a chave mudou durante a analise; exame invalido")
    chave = json.loads(arq_chave.read_text(encoding="utf-8"))
    inj = [resultados[k] for k, v in chave.items() if v]
    isc = [resultados[k] for k, v in chave.items() if not v]
    return inj, isc, sha_chave


def bloco_iscas(isc, alfa):
    if not isc:
        return {"n_iscas": 0}, True
    rej = sum(j["rejeita_nulo"] for j in isc)
    lim = teto(len(isc), alfa)
    return {"n_iscas": len(isc), "rejeicoes_nas_iscas": rej, "teto_iscas": lim}, rej <= lim


def cmd_poder(a):
    sha0 = sha(a.analisador)
    eps = a.eps_base * math.sqrt(max(1.0, a.kappa))
    inj, isc, sha_chave = rodada_cega(a, eps, Path(a.dir), Path(a.dir_chave))
    cruzaram = sum(j["rejeita_nulo"] for j in inj)
    iscas, ok_iscas = bloco_iscas(isc, a.alfa)
    mudou = sha(a.analisador) != sha0
    relatar({"exame": "poder", "eps_base": a.eps_base, "kappa_hat": a.kappa, "eps_injetado": eps,
             "n_injetados": len(inj), "cruzaram": cruzaram, "minimo": a.min_cruzar, **iscas,
             "analisador_sha256": sha0, "analisador_mudou_no_meio": mudou, "chave_sha256": sha_chave,
             "passou": cruzaram >= a.min_cruzar and ok_iscas and not mudou}, a.relatorio)


def cmd_cobertura(a):
    sha0 = sha(a.analisador)
    inj, isc, sha_chave = rodada_cega(a, a.eps, Path(a.dir), Path(a.dir_chave))
    em_fracasso = sum(j["zona"] == "Fracasso" for j in inj)
    zonas = {z: sum(j["zona"] == z for j in inj) for z in sorted(ZONAS)}
    iscas, ok_iscas = bloco_iscas(isc, a.alfa)
    mudou = sha(a.analisador) != sha0
    relatar({"exame": "cobertura do eps_sup", "eps_injetado": a.eps, "n_injetados": len(inj),
             "em_fracasso": em_fracasso, "maximo": a.max_fracasso, "zonas": zonas, **iscas,
             "analisador_sha256": sha0, "analisador_mudou_no_meio": mudou, "chave_sha256": sha_chave,
             "passou": em_fracasso <= a.max_fracasso and ok_iscas and not mudou}, a.relatorio)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = {}
    for nome in ("nulo", "estresse", "poder", "cobertura"):
        s[nome] = sub.add_parser(nome)
        s[nome].add_argument("--sim-cmd", required=True)
        s[nome].add_argument("--ana-cmd", required=True)
        s[nome].add_argument("--analisador", required=True, help="arquivo do analisador, para conferir o hash")
        s[nome].add_argument("--dir", required=True)
        s[nome].add_argument("--alfa", type=float, default=0.005)
        s[nome].add_argument("--relatorio")
    for nome in ("nulo", "estresse"):
        s[nome].add_argument("--n", type=int, default=5000)
        s[nome].add_argument("--semente-mestra", type=int)
    s["estresse"].add_argument("--cenarios", default=",".join(CENARIOS_ESTRESSE))
    for nome in ("poder", "cobertura"):
        s[nome].add_argument("--n", type=int, default=100)
        s[nome].add_argument("--n-iscas", type=int, default=0)
        s[nome].add_argument("--dir-chave", required=True)
    s["poder"].add_argument("--eps-base", type=float, default=2.7e-5)
    s["poder"].add_argument("--kappa", type=float, required=True, help="kappa-chapeu fixado no pre-registro")
    s["poder"].add_argument("--min-cruzar", type=int, default=95)
    s["cobertura"].add_argument("--eps", type=float, default=1.5e-5)
    s["cobertura"].add_argument("--max-fracasso", type=int, default=11)
    a = ap.parse_args()
    {"nulo": cmd_nulo, "estresse": cmd_estresse, "poder": cmd_poder, "cobertura": cmd_cobertura}[a.cmd](a)


if __name__ == "__main__":
    main()
