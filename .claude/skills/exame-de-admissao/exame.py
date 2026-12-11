#!/usr/bin/env python3
"""Exame de admissão do analisador: nulos e injeção cega.

O exame não conhece o formato dos dados. Ele chama dois comandos do pipeline:
  - simulador: gera um conjunto de dados sintético completo (um experimento inteiro)
      marcadores: {semente} {eps} {saida}
  - analisador: analisa um conjunto e grava um JSON com o campo booleano "rejeita_nulo"
      (a regra de decisão completa do pré-registro, olhada intermediária incluída)
      marcadores: {dados} {saida_json}

Subcomandos:
  nulo     N experimentos sem efeito; a contagem de rejeições tem de cair no intervalo
           binomial exato de 99% em torno de N·alfa.
  injecao  I conjuntos com efeito e S iscas nulas, embaralhados com nomes opacos. A chave
           fica num diretório separado e só é lida depois que todos foram analisados. O
           hash do analisador é conferido antes e depois: se mudar no meio, o exame é nulo.
           Passa se recuperação >= min e se as rejeições nas iscas caem no intervalo de 99%.

Só usa a biblioteca padrão. Código de saída: 0 passou, 1 falhou, 2 erro de uso.
"""
import argparse, hashlib, json, math, random, secrets, shlex, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def binom_pmf(i, n, p):
    if p <= 0:
        return 1.0 if i == 0 else 0.0
    if p >= 1:
        return 1.0 if i == n else 0.0
    return math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
                    + i * math.log(p) + (n - i) * math.log1p(-p))


def intervalo_99(n, p):
    """Menor lo e maior hi com P(X<lo) <= 0,005 e P(X>hi) <= 0,005 (binomial exata)."""
    pmf = [binom_pmf(i, n, p) for i in range(n + 1)]
    acum, lo = 0.0, 0
    while lo <= n and acum + pmf[lo] <= 0.005:
        acum += pmf[lo]
        lo += 1
    acum, hi = 0.0, n
    while hi >= 0 and acum + pmf[hi] <= 0.005:
        acum += pmf[hi]
        hi -= 1
    return lo, hi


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
    return j["rejeita_nulo"]


def relatar(rel, caminho):
    rel["gerado_em_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    txt = json.dumps(rel, ensure_ascii=False, indent=2)
    if caminho:
        Path(caminho).parent.mkdir(parents=True, exist_ok=True)
        Path(caminho).write_text(txt + "\n", encoding="utf-8")
    print(txt)
    sys.exit(0 if rel["passou"] else 1)


def cmd_nulo(a):
    sha0 = sha(a.analisador)
    d = Path(a.dir)
    d.mkdir(parents=True, exist_ok=True)
    rng = random.Random(a.semente_mestra if a.semente_mestra is not None else secrets.randbits(64))
    rej = 0
    for i in range(a.n):
        dados, sj = d / f"nulo-{i:05d}.dat", d / f"nulo-{i:05d}.json"
        rodar(a.sim_cmd, semente=rng.getrandbits(63), eps=0, saida=str(dados))
        rej += analisar(a.ana_cmd, dados, sj)
    lo, hi = intervalo_99(a.n, a.alfa)
    mudou = sha(a.analisador) != sha0
    relatar({"exame": "nulo", "n": a.n, "alfa": a.alfa, "rejeicoes": rej, "taxa": rej / a.n,
             "intervalo_99_aceito": [lo, hi], "analisador_sha256": sha0, "analisador_mudou_no_meio": mudou,
             "passou": (lo <= rej <= hi) and not mudou}, a.relatorio)


def cmd_injecao(a):
    sha0 = sha(a.analisador)
    d, dk = Path(a.dir), Path(a.dir_chave)
    d.mkdir(parents=True, exist_ok=True)
    dk.mkdir(parents=True, exist_ok=True)
    try:
        dk.resolve().relative_to(d.resolve())
        sys.exit("ERRO: o diretorio da chave nao pode ficar dentro do diretorio dos dados")
    except ValueError:
        pass
    # 1. preparo cego: nomes opacos, ordem embaralhada, chave em diretorio separado
    itens = [True] * a.n_injetados + [False] * a.n_iscas
    random.SystemRandom().shuffle(itens)
    chave = {}
    for injetado in itens:
        nome = secrets.token_hex(8)
        chave[nome] = injetado
        rodar(a.sim_cmd, semente=secrets.randbits(63), eps=a.eps if injetado else 0, saida=str(d / f"{nome}.dat"))
    arq_chave = dk / "chave-injecao-exame.json"
    arq_chave.write_text(json.dumps(chave), encoding="utf-8")
    sha_chave = sha(arq_chave)
    del chave  # a partir daqui a analise roda sem a chave em memoria
    # 2. analise de todos os conjuntos, sem a chave
    resultados = {}
    for dados in sorted(d.glob("*.dat")):
        resultados[dados.stem] = analisar(a.ana_cmd, dados, d / f"{dados.stem}.json")
    mudou = sha(a.analisador) != sha0
    # 3. so agora a chave e lida
    if sha(arq_chave) != sha_chave:
        sys.exit("ERRO: a chave mudou durante a analise; exame invalido")
    chave = json.loads(arq_chave.read_text(encoding="utf-8"))
    inj = [resultados[n] for n, v in chave.items() if v]
    isc = [resultados[n] for n, v in chave.items() if not v]
    rec = sum(inj) / len(inj) if inj else 0.0
    rej_isca = sum(isc)
    lo, hi = intervalo_99(len(isc), a.alfa) if isc else (0, 0)
    relatar({"exame": "injecao-cega", "eps_injetado": a.eps, "n_injetados": len(inj), "n_iscas": len(isc),
             "recuperados": sum(inj), "taxa_recuperacao": rec, "recuperacao_minima": a.min_rec,
             "rejeicoes_nas_iscas": rej_isca, "intervalo_99_iscas": [lo, hi],
             "analisador_sha256": sha0, "analisador_mudou_no_meio": mudou, "chave_sha256": sha_chave,
             "passou": rec >= a.min_rec and (lo <= rej_isca <= hi) and not mudou}, a.relatorio)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for nome in ("nulo", "injecao"):
        s = sub.add_parser(nome)
        s.add_argument("--sim-cmd", required=True)
        s.add_argument("--ana-cmd", required=True)
        s.add_argument("--analisador", required=True, help="arquivo do analisador, para conferir o hash")
        s.add_argument("--dir", required=True)
        s.add_argument("--alfa", type=float, default=0.005)
        s.add_argument("--relatorio")
    sub.choices["nulo"].add_argument("--n", type=int, default=2000)
    sub.choices["nulo"].add_argument("--semente-mestra", type=int)
    sub.choices["injecao"].add_argument("--dir-chave", required=True)
    sub.choices["injecao"].add_argument("--n-injetados", type=int, default=100)
    sub.choices["injecao"].add_argument("--n-iscas", type=int, default=100)
    sub.choices["injecao"].add_argument("--eps", type=float, required=True)
    sub.choices["injecao"].add_argument("--min-rec", type=float, default=0.95)
    a = ap.parse_args()
    {"nulo": cmd_nulo, "injecao": cmd_injecao}[a.cmd](a)


if __name__ == "__main__":
    main()
