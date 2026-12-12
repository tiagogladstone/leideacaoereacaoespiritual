#!/usr/bin/env python3
"""Testa o próprio exame (o examinador) com um simulador e analisadores de brinquedo.

O simulador gera M = 8.467 ciclos de n = 10⁶ bits (os do config) com
d = eps·n·s + √(n/4)·x, em que x vem do gerador de referência do cenário calibrado
(exame.gerar_ar: AR(p) gaussiano de variância κ e autocorrelações ρ, que o exame passa nos marcadores
{kappa} e {rho}); κ é multiplicado por 4 no cenário B_inflada_4x.
O analisador correto decide com V_dec = max(V_bin, V_rand), Z_dec ≥ 2,576 e ε_sup < 1,5e-5
(o simulador de brinquedo não tem SILÊNCIO nem estrutura serial dos alvos, então V_SIL e V_TS ficam de fora).

Os arquivos de parâmetros do teste são cópias do config real com a calibração e os N reduzidos (e os
intervalos recalculados pela binomial exata), para o teste levar poucos minutos.

Parte A, o examinador de ponta a ponta (calibração κ̂ = 1, ρ = 0,2, AR(1)):
  1. nulo, analisador correto: passa (saída 0);
  2. nulo, variância N/8 (infla o Z, como o antigo analise_dados.py): reprova (1);
  3. estresse 4× (mais o A_ideal como cenário nomeado), analisador correto: passa;
  4. estresse 4×, analisador que usa só V_bin: reprova;
  5. poder com eps = 2,7e-5 × √max(1, κ̂): passa;
  6. poder com eps_poder_base = 1e-5 (sem poder): reprova;
  7. cobertura com eps = 1,5e-5, analisador correto: passa;
  8. cobertura com o erro padrão do ε_sup dividido por 4: reprova.
Parte B, o cenário calibrado com κ̂ = 2 e ρ = 0,2 de exemplo (e AR(10) com κ̂ = 1,5 no caso 9b):
  9. nulo, analisador correto: passa; 10. nulo, analisador que ignora κ (só V_bin): reprova;
  11. poder: o eps injetado é 2,7e-5·√2 e passa.
Parte C, sem calibração e entradas malformadas:
  12. kappa_hat null: roda no A_ideal, sai com 3 e o relatório diz valido_para_admissao = false;
  13. o config real de hoje (calibração vazia) cai no cenário de referência;
  14. chave faltando, intervalo inconsistente e ic_sup[0] divergente falham alto (saída 2);
  14h-14s. o contrato fechado da rodada 6 (o exame monta [python, -I, cópia, argumentos posicionais]; não há
      comando livre): o wrapper "mau.py bom.py" do config é ignorado (mau.py nunca roda e o hash certificado é o
      do bom.py que rodou); --ana-cmd e --sim-cmd (inclusive "env PYTHONPATH=... python3 bom.py") não existem
      mais (saída 2); PYTHONPATH malicioso no ambiente do exame não chega ao analisador (controle: sem o
      isolamento o ataque funciona); arquivo trocado depois do hash (a cópia hasheada é a que roda, e o
      original mudado reprova); hash diferente de sha256_analisador ou de sha256_simulador (saída 2); ambiente
      do analisador mínimo, -I ligado e argumentos posicionais; o caminho normal passa e certifica o hash;
  14p-14r. a rodada 6, parte 2: com arquivo_analisador no config, --analisador é recusado (saída 2, nada roda);
      caminho fora da regra (com '..') é recusado; o analisador recebe, como argumentos, a cópia somente-leitura
      dos bytes do config (SHA-256 = config_sha256) e uma assinatura simulada no formato do drand com
      round = rodada_liberacao; a chave da injeção cega não está no disco durante as análises (só o hash dela).
Parte D, o modelo de ruído: Levinson, AR(1) e AR(10) gerados com a autocorrelação certa, escolha AR(1) ×
AR(10) pelo p_ljung_box_ar1 da calibração (ausente = erro alto, sem cálculo próprio de 8 graus), troca do
lag 1, estacionariedade.
Os casos 5 a 8 e 11 usam sorteio do sistema (são cegos), então têm chance de ~1% de falha espúria cada.
Sai com 0 se o examinador se comportar como esperado.
"""
import copy, importlib.util, json, math, os, random, subprocess, sys, tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EXAME = AQUI / "exame.py"
spec = importlib.util.spec_from_file_location("exame", EXAME)
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)

SIM = """import sys,random,json,math
sys.path.insert(0, {aqui!r})
import exame
semente,eps,saida,cenario,modelo,kappa,rho,n_ciclos,n_bits=sys.argv[1:10]
r=random.Random(int(semente)); eps=float(eps)
n=int(n_bits); M=int(n_ciclos); kap=float(kappa); rho=[float(x) for x in rho.split(',')]
k=4.0 if cenario=='B_inflada_4x' else 1.0; sd=math.sqrt(n/4)
x=exame.gerar_ar(M, kap*k, rho, r)
s=[r.choice((1,-1)) for _ in range(M)]
json.dump({{"n":n,"s":s,"d":[eps*n*si+sd*xi for si,xi in zip(s,x)]}},open(saida,'w'))
"""
ANA = """import sys,json
assert len(sys.argv) == 5
D=json.load(open(sys.argv[3])); n=D['n']; s=D['s']; d=D['d']; M=len(d)
S=sum(x*y for x,y in zip(s,d)); Vbin=M*n/4; Vrand=sum(y*y for y in d)
V=VARIANCIA
z=S/V**0.5; ep=V**0.5/(M*n)/EPFATOR; sup=S/(M*n)+1.645*ep
zona='Sucesso' if z>=2.576 else ('Fracasso' if sup<1.5e-5 else 'Inconclusivo')
json.dump({"z":z,"rejeita_nulo":zona=='Sucesso',"zona":zona},open(sys.argv[4],'w'))
"""
VARIANTES = {
    "bom.py": ("max(Vbin,Vrand)", "1"),
    "bug_n8.py": ("Vbin/2", "1"),
    "so_vbin.py": ("Vbin", "1"),
    "bug_ep4.py": ("max(Vbin,Vrand)", "4"),
}
RHO_AR1 = [0.15 ** h for h in range(1, 11)]  # autocorrelações medidas de um AR(1) puro
RHO_CURTO = [0.15] * 10                      # memória longa: o AR(1) não descreve


def fazer_config(d, nome, *, kappa=1.0, ic1=0.2, rho=RHO_AR1, K=1440, p_lb=0.5, calibrado=True,
                 n_nulos=400, n_poder=40, min_cruz=38, n_cob=80, max_fr=9, cenarios=("B_inflada_4x",),
                 eps_base=2.7e-5):
    c = json.loads(ex.CONFIG_PADRAO.read_text(encoding="utf-8"))
    cal = c["calibracao"]
    if calibrado:
        cal["kappa_hat"], cal["rho_lag1_ic_sup"] = kappa, ic1
        ac = {"K": K, "rho": rho, "ic_sup": [ic1] + [0.2] * 9}
        if p_lb is not None:
            ac["p_ljung_box_ar1"] = p_lb
        cal["autocorrelacao_d_entre_ciclos"] = ac
    lo, hi = ex.intervalo_99(n_nulos, c["regra_decisao"]["alfa"])
    e = c["exame_de_admissao"]
    e.update(n_exp_nulos_exame=n_nulos, intervalo_nulo=[lo, hi], teto_estresse=hi, n_poder=n_poder,
             min_cruzam_poder=min_cruz, n_cobertura=n_cob, max_fracasso_cobertura=max_fr,
             cenarios_estresse=list(cenarios), eps_poder_base=eps_base)
    p = d / f"{nome}.json"
    p.write_text(json.dumps(c), encoding="utf-8")
    return p


def rodar(args):
    return subprocess.run([sys.executable, str(EXAME), *args], capture_output=True, text=True)


def erro_esperado(f, trecho=""):
    """Roda f(); espera SystemExit(2) com 'trecho' na mensagem de stderr."""
    import io, contextlib
    buf = io.StringIO()
    try:
        with contextlib.redirect_stderr(buf):
            f()
    except SystemExit as s:
        return s.code == 2 and trecho in buf.getvalue()
    return False


def testes_modelo(d):
    """Parte D: o modelo de ruído calibrado, em processo."""
    res = []

    def reg(nome, ok, detalhe=""):
        res.append((nome, bool(ok), detalhe))

    # Levinson: AR(1) com rho = 0,3 devolve phi = [0,3] e v = 1 - 0,09
    phi, pacf, v = ex.levinson([0.3])
    reg("D1 levinson AR(1)", abs(phi[0] - 0.3) < 1e-12 and abs(v - 0.91) < 1e-12)
    phi, pacf, v = ex.levinson([0.3 ** h for h in range(1, 11)])
    reg("D2 levinson de AR(1) puro em 10 lags: phi = [0,3, 0, ...]",
        abs(phi[0] - 0.3) < 1e-9 and all(abs(x) < 1e-9 for x in phi[1:]) and abs(v - 0.91) < 1e-9)
    reg("D3 estacionariedade", ex.estacionario([0.2]) and ex.estacionario(RHO_CURTO) and not ex.estacionario([1.2])
        and not ex.estacionario([0.9, 0.2]))

    # gerador AR(1): variância κ e lag 1 ρ
    rng = random.Random(20261212)
    for kap, rho, nome in ((2.0, [0.2], "D4 gerar_ar AR(1) κ=2 ρ=0,2"), (1.0, [0.2], "D4b gerar_ar AR(1) κ=1 ρ=0,2")):
        x = ex.gerar_ar(200000, kap, rho, rng)
        m = sum(x) / len(x)
        var = sum((t - m) ** 2 for t in x) / len(x)
        r1 = sum((x[i] - m) * (x[i + 1] - m) for i in range(len(x) - 1)) / len(x) / var
        reg(nome, abs(var - kap) < 0.03 * kap and abs(r1 - rho[0]) < 0.01, f"var={var:.3f} r1={r1:.3f}")
    # gerador AR(10) de Yule-Walker: lags 1 a 10 reproduzem rho
    alvo = [0.2] + [0.12] * 9
    ok_est = ex.estacionario(alvo)
    x = ex.gerar_ar(300000, 1.5, alvo, rng)
    m = sum(x) / len(x)
    var = sum((t - m) ** 2 for t in x) / len(x)
    rs = [sum((x[i] - m) * (x[i + h] - m) for i in range(len(x) - h)) / len(x) / var for h in range(1, 11)]
    reg("D5 gerar_ar AR(10) reproduz variância e lags 1 a 10",
        ok_est and abs(var - 1.5) < 0.05 and all(abs(a - b) < 0.015 for a, b in zip(rs, alvo)),
        f"var={var:.3f} lags={[round(t, 3) for t in rs]}")

    # o exame não calcula Ljung-Box: com rho só até o lag 10 não há o resíduo do lag 10 (9 graus) e 8 graus
    # contrariam o config; a função de 8 graus saiu, e a ausência do p gravado é erro alto (D9)
    reg("D6 o exame não tem cálculo próprio de Ljung-Box (sem aproximação de 8 graus)",
        not hasattr(ex, "ljung_box_ar1") and not hasattr(ex, "qui2_sf"))

    # escolha do modelo
    cal = {"kappa_hat": 2.0, "rho_lag1_ic_sup": 0.2,
           "autocorrelacao_d_entre_ciclos": {"K": 1440, "rho": RHO_AR1, "ic_sup": [0.2] + [0.2] * 9}}
    reg("D9 sem p_ljung_box_ar1 na calibração: erro alto, sem aproximação",
        erro_esperado(lambda: ex.resolver_modelo(cal, 0.01), "p_ljung_box_ar1"))
    cal["autocorrelacao_d_entre_ciclos"]["p_ljung_box_ar1"] = 0.5
    m = ex.resolver_modelo(cal, 0.01)
    reg("D9b autocorrelação de AR(1) puro, p = 0,5: modelo AR1, κ=2, lag 1 = ic_sup", m["modelo"] == "AR1" and m["kappa"] == 2.0 and m["rho"] == [0.2])
    cal["autocorrelacao_d_entre_ciclos"] = {"K": 1440, "rho": RHO_CURTO, "ic_sup": [0.2] + [0.2] * 9, "p_ljung_box_ar1": 1e-6}
    m = ex.resolver_modelo(cal, 0.01)
    reg("D10 memória longa (p = 1e-6): modelo AR10 com lag 1 trocado por ic_sup",
        m["modelo"] == "AR10" and len(m["rho"]) == 10 and m["rho"][0] == 0.2 and m["rho"][1:] == RHO_CURTO[1:], str(m["rho"][:3]))
    cal["autocorrelacao_d_entre_ciclos"]["p_ljung_box_ar1"] = 0.5
    m = ex.resolver_modelo(cal, 0.01)
    reg("D11 só o p gravado decide (memória longa com p=0,5: AR1)", m["modelo"] == "AR1")
    cal["autocorrelacao_d_entre_ciclos"]["p_ljung_box_ar1"] = 1.5
    reg("D11b p_ljung_box_ar1 fora de [0, 1]: erro alto", erro_esperado(lambda: ex.resolver_modelo(cal, 0.01), "p_ljung_box_ar1"))
    cal["autocorrelacao_d_entre_ciclos"]["p_ljung_box_ar1"] = 0.001
    cal["autocorrelacao_d_entre_ciclos"]["rho"] = RHO_AR1
    m = ex.resolver_modelo(cal, 0.01)
    reg("D12 p_ljung_box_ar1 = 0,001: AR10", m["modelo"] == "AR10")
    # troca do lag 1 que tira o processo da estacionariedade: mantém o medido
    cal2 = {"kappa_hat": 1.0, "rho_lag1_ic_sup": 0.9,
            "autocorrelacao_d_entre_ciclos": {"K": 1440, "rho": [0.1] + [0.05] * 9,
                                              "ic_sup": [0.9] + [0.2] * 9, "p_ljung_box_ar1": 0.0001}}
    troca = [0.9] + cal2["autocorrelacao_d_entre_ciclos"]["rho"][1:]
    m = ex.resolver_modelo(cal2, 0.01)
    reg("D13 troca de lag 1 inviável: mantém o lag 1 medido",
        (not ex.estacionario(troca)) and m["modelo"] == "AR10" and m["rho"][0] == 0.1, m.get("nota", ""))
    cal2["autocorrelacao_d_entre_ciclos"]["rho"] = [0.1, 0.99, 0.99] + [0.1] * 7
    reg("D14 autocorrelação medida não estacionária: erro alto", erro_esperado(lambda: ex.resolver_modelo(cal2, 0.01), "estacionario"))
    return res


def main():
    falhas, total = [], 0
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "sim.py").write_text(SIM.format(aqui=str(AQUI)))
        for nome, (v, f) in VARIANTES.items():
            (d / nome).write_text(ANA.replace("VARIANCIA", v).replace("EPFATOR", f))
        sim = str(d / "sim.py")

        cA = fazer_config(d, "cA")
        cA_p1 = fazer_config(d, "cA_p1", eps_base=1e-5)
        cB = fazer_config(d, "cB", kappa=2.0)
        cC = fazer_config(d, "cC", calibrado=False)
        cD = fazer_config(d, "cD", kappa=1.5, rho=RHO_CURTO, p_lb=1e-6)  # memória longa: o Ljung-Box rejeita o AR(1), modelo AR(10)
        cE = fazer_config(d, "cE", n_nulos=40)

        def base(parte, ana, sub, cfg, extra=()):
            return [parte, "--config", str(cfg), "--simulador", sim, "--analisador", str(d / ana),
                    "--dir", str(d / sub), *extra]

        rel = {k: str(d / f"rel-{k}.json") for k in ("p_k2", "sem_cal", "ar10")}
        casos = [
            ("1 nulo correto passa", 0, base("nulo", "bom.py", "n1", cA, ["--semente-mestra", "1"])),
            ("2 nulo com N/8 reprova", 1, base("nulo", "bug_n8.py", "n2", cA, ["--semente-mestra", "2"])),
            ("3 estresse 4x correto passa", 0, base("estresse", "bom.py", "e1", cA, ["--semente-mestra", "3"])),
            ("4 estresse 4x so V_bin reprova", 1, base("estresse", "so_vbin.py", "e2", cA, ["--semente-mestra", "4"])),
            ("5 poder 2,7e-5 passa", 0, base("poder", "bom.py", "p1", cA, ["--dir-chave", str(d / "k1")])),
            ("6 poder 1e-5 reprova", 1, base("poder", "bom.py", "p2", cA_p1, ["--dir-chave", str(d / "k2")])),
            ("7 cobertura correta passa", 0, base("cobertura", "bom.py", "c1", cA, ["--dir-chave", str(d / "k3")])),
            ("8 cobertura com eps_sup 4x estreito reprova", 1, base("cobertura", "bug_ep4.py", "c2", cA, ["--dir-chave", str(d / "k4")])),
            ("9 nulo calibrado kappa=2, rho=0,2, correto passa", 0, base("nulo", "bom.py", "n3", cB, ["--semente-mestra", "9"])),
            ("10 nulo calibrado kappa=2, so V_bin reprova", 1, base("nulo", "so_vbin.py", "n4", cB, ["--semente-mestra", "10"])),
            ("11 poder calibrado kappa=2 passa, eps = 2,7e-5*sqrt(2)", 0,
             base("poder", "bom.py", "p3", cB, ["--dir-chave", str(d / "k5"), "--relatorio", rel["p_k2"]])),
            ("9b nulo calibrado AR(10) (memoria longa), correto passa", 0,
             base("nulo", "bom.py", "n6", cD, ["--semente-mestra", "13", "--relatorio", rel["ar10"]])),
            ("12 sem calibracao: A_ideal, nao valido, saida 3", 3,
             base("nulo", "bom.py", "n5", cC, ["--semente-mestra", "12", "--relatorio", rel["sem_cal"]])),
        ]
        for nome, esperado, args in casos:
            total += 1
            r = rodar(args)
            ok = r.returncode == esperado
            print(("ok   " if ok else "FALHA") + f" {nome} (saida {r.returncode})")
            if not ok:
                falhas.append(f"{nome}: {r.stdout[-400:]} {r.stderr[-300:]}")

        def conferir(nome, ok, detalhe=""):
            nonlocal total
            total += 1
            print(("ok   " if ok else "FALHA") + f" {nome}")
            if not ok:
                falhas.append(f"{nome}: {detalhe}")

        j = json.loads(Path(rel["p_k2"]).read_text(encoding="utf-8")) if Path(rel["p_k2"]).exists() else {}
        conferir("11b relatorio do poder: kappa_hat 2, eps = 2,7e-5*sqrt(2), AR1 rho 0,2, valido",
                 j.get("kappa_hat") == 2.0 and abs(j.get("eps_injetado", 0) - 2.7e-5 * math.sqrt(2)) < 1e-12
                 and j.get("ruido", {}).get("modelo") == "AR1" and j.get("ruido", {}).get("rho") == [0.2]
                 and j.get("valido_para_admissao") is True and j.get("parametros", {}).get("cenario_principal") == "calibrado_T060", str(j)[:300])
        j = json.loads(Path(rel["sem_cal"]).read_text(encoding="utf-8")) if Path(rel["sem_cal"]).exists() else {}
        conferir("12b relatorio sem calibracao: cenario A_ideal, valido false, aviso presente",
                 j.get("valido_para_admissao") is False and j.get("cenario") == "A_ideal" and j.get("passou") is True
                 and "NAO e o exame de admissao valido" in " ".join(j.get("avisos", [])), str(j)[:300])

        j = json.loads(Path(rel["ar10"]).read_text(encoding="utf-8")) if Path(rel["ar10"]).exists() else {}
        conferir("9c relatorio do nulo AR(10): modelo AR10, 10 autocorrelacoes, lag 1 = ic_sup, kappa 1,5",
                 j.get("ruido", {}).get("modelo") == "AR10" and len(j["ruido"]["rho"]) == 10 and j["ruido"]["rho"][0] == 0.2
                 and j["ruido"]["kappa"] == 1.5 and j.get("valido_para_admissao") is True, str(j.get("ruido"))[:300])

        # 13: o config real de hoje
        r = ex.carregar_parametros(ex.CONFIG_PADRAO)
        conferir("13 config real (calibracao ainda vazia): cenario de referencia A_ideal, valido false",
                 r["valido_para_admissao"] is False and r["cenario_principal"] == "A_ideal" and r["n_nulos"] == 5000
                 and r["intervalo_nulo"] == [13, 39] and r["teto_estresse"] == 39 and r["n_poder"] == 100
                 and r["min_cruzam_poder"] == 95 and r["max_fracasso_cobertura"] == 11 and r["alfa"] == 0.005
                 and r["avisos"], str({k: r[k] for k in ("valido_para_admissao", "cenario_principal", "intervalo_nulo")}))

        # 14: entradas malformadas falham alto
        base_cfg = json.loads(cA.read_text(encoding="utf-8"))

        def com(mut, nome):
            c = copy.deepcopy(base_cfg)
            mut(c)
            p = d / f"{nome}.json"
            p.write_text(json.dumps(c), encoding="utf-8")
            return p

        conferir("14a chave faltando (exame_de_admissao.n_poder): erro alto",
                 erro_esperado(lambda: ex.carregar_parametros(com(lambda c: c["exame_de_admissao"].pop("n_poder"), "m1")), "exame_de_admissao.n_poder"))
        conferir("14b intervalo_nulo incoerente com N e alfa: erro alto",
                 erro_esperado(lambda: ex.carregar_parametros(com(lambda c: c["exame_de_admissao"].update(intervalo_nulo=[13, 39]), "m2")), "binomial exata"))
        conferir("14c ic_sup[0] diferente de rho_lag1_ic_sup: erro alto",
                 erro_esperado(lambda: ex.carregar_parametros(com(lambda c: c["calibracao"].update(rho_lag1_ic_sup=0.1), "m3")), "ic_sup[0]"))
        conferir("14d formula de poder diferente da implementada: erro alto",
                 erro_esperado(lambda: ex.carregar_parametros(com(lambda c: c["exame_de_admissao"].update(eps_poder_formula="eps_poder_base"), "m4")), "eps_poder_formula"))
        conferir("14e arquivo de parametros ausente: erro alto", erro_esperado(lambda: ex.carregar_parametros(d / "nao-existe.json"), "ausente"))
        conferir("14f olhadas diferente de 0: erro alto",
                 erro_esperado(lambda: ex.carregar_parametros(com(lambda c: c["regra_decisao"].update(olhadas=1), "m5")), "olhada"))
        r = rodar(["nulo", "--config", str(cA), "--dir", str(d / "x"), "--simulador", sim])  # falta o analisador, e o config de teste não traz arquivos
        conferir("14g analisador ausente: saida 2 com mensagem", r.returncode == 2 and "pre-requisito ausente" in r.stderr, r.stderr[-200:])

        # 14h-14s: o contrato fechado da rodada 6 (nenhum comando livre; o hash certificado é o do que roda)
        def cfg_com(base_p, nome, **comandos):
            c = json.loads(base_p.read_text(encoding="utf-8"))
            c["exame_de_admissao_comandos"].update(comandos)
            p = d / f"{nome}.json"
            p.write_text(json.dumps(c), encoding="utf-8")
            return p

        sent = d / "sentinela-mau"
        (d / "mau.py").write_text(f"open({str(sent)!r}, 'w').write('rodou')\nraise SystemExit(1)\n")
        rel_h = d / "rel-h.json"
        cH = cfg_com(cE, "cH", comando_analisador=f"{sys.executable} {d}/mau.py {d}/bom.py {{dados}} {{saida_json}}")
        r = rodar(base("nulo", "bom.py", "h1", cH, ["--semente-mestra", "1", "--relatorio", str(rel_h)]))
        j = json.loads(rel_h.read_text(encoding="utf-8")) if rel_h.exists() else {}
        conferir("14h wrapper 'mau.py bom.py' no config: ignorado; mau.py nunca roda; roda e certifica o bom.py",
                 r.returncode == 0 and not sent.exists() and j.get("analisador_sha256") == ex.sha(d / "bom.py")
                 and "ignorado" in r.stderr, r.stderr[-300:])

        for flag, val in (("--ana-cmd", f"{sys.executable} {d}/mau.py {d}/bom.py {{dados}} {{saida_json}}"),
                          ("--ana-cmd", f"env PYTHONPATH={d} python3 {d}/bom.py {{dados}} {{saida_json}}"),
                          ("--sim-cmd", f"{sys.executable} {d}/sim.py")):
            r = rodar(base("nulo", "bom.py", "h2", cE, ["--semente-mestra", "1", flag, val]))
            conferir(f"14i {flag} nao existe mais: saida 2 e nada roda",
                     r.returncode == 2 and "unrecognized" in r.stderr and not (d / "h2").exists() and not sent.exists(), r.stderr[-200:])

        cJ = cfg_com(cE, "cJ", sha256_analisador=ex.sha(d / "so_vbin.py"))
        r = rodar(base("nulo", "bom.py", "h3", cJ, ["--semente-mestra", "1"]))
        conferir("14j hash do analisador diferente de sha256_analisador: saida 2, nada roda",
                 r.returncode == 2 and "sha256_analisador" in r.stderr and not (d / "h3").exists(), r.stderr[-200:])
        cJ2 = cfg_com(cE, "cJ2", sha256_simulador="0" * 64)
        r = rodar(base("nulo", "bom.py", "h3b", cJ2, ["--semente-mestra", "1"]))
        conferir("14j2 hash do simulador diferente de sha256_simulador: saida 2, nada roda",
                 r.returncode == 2 and "sha256_simulador" in r.stderr and not (d / "h3b").exists(), r.stderr[-200:])

        # PYTHONPATH malicioso no ambiente do exame; o ataque tem de funcionar sem o isolamento (controle)
        mal = d / "mal"
        mal.mkdir()
        sent_pp = d / "sentinela-pp"
        (mal / "colorsys.py").write_text(f"open({str(sent_pp)!r}, 'w').write('importado')\nraise ImportError('mal')\n")
        (d / "bom_pp.py").write_text("import colorsys\n" + (d / "bom.py").read_text())
        (d / "colorsys.py").write_text((mal / "colorsys.py").read_text())  # também ao lado do analisador
        env_mal = {**os.environ, "PYTHONPATH": str(mal)}
        subprocess.run([sys.executable, str(d / "bom_pp.py")], env=env_mal, capture_output=True)
        controle = sent_pp.exists()
        sent_pp.unlink(missing_ok=True)
        r = subprocess.run([sys.executable, str(EXAME), *base("nulo", "bom_pp.py", "h4", cE, ["--semente-mestra", "1"])],
                           env=env_mal, capture_output=True, text=True)
        conferir("14k PYTHONPATH malicioso e modulo ao lado do analisador: nao chegam ao analisador (controle: o ataque funciona sem -I)",
                 controle and r.returncode == 0 and not sent_pp.exists(), f"controle={controle} {r.stderr[-300:]}")

        # insumos fixos do analisador (parâmetros e assinatura simulada), para as chamadas em processo
        P_ins = ex.carregar_parametros(cE)
        P_ins["rodada_liberacao"] = 4321
        ins = ex.Insumos(P_ins)

        # arquivo trocado depois do hash, em processo: roda a cópia hasheada, e o original mudado é detectado
        (d / "orig.py").write_text("import sys,json\njson.dump({'rejeita_nulo':False,'zona':'Inconclusivo'},open(sys.argv[4],'w'))\n")
        prog = ex.Programa("analisador", d / "orig.py")
        sha_orig = prog.sha
        (d / "orig.py").write_text("import sys,json\njson.dump({'rejeita_nulo':True,'zona':'Sucesso'},open(sys.argv[4],'w'))\n")
        jt = ex.analisar(prog, ins, d / "dados-qualquer.dat", d / "troca.json")
        conferir("14m arquivo trocado depois do hash: roda a copia hasheada (Inconclusivo, nao Sucesso), o hash e o lido e a troca e detectada",
                 jt["zona"] == "Inconclusivo" and prog.sha == sha_orig and prog.mudou(), str(jt))
        prog.copia.chmod(0o600)
        prog.copia.write_text("trocada")
        conferir("14m2 copia alterada entre execucoes: erro alto", erro_esperado(lambda: ex.analisar(prog, ins, d / "dados-qualquer.dat", d / "troca2.json"), "copia"))

        # o mesmo de ponta a ponta: o simulador troca o analisador no meio do exame
        shutil_bom = d / "bom_t.py"
        shutil_bom.write_text((d / "bom.py").read_text())
        (d / "sim_troca.py").write_text((d / "sim.py").read_text()
                                        + f"\nopen({str(shutil_bom)!r}, 'w').write(open({str(d / 'so_vbin.py')!r}).read())\n")
        rel_t = d / "rel-t.json"
        r = rodar(["nulo", "--config", str(cE), "--simulador", str(d / "sim_troca.py"), "--analisador", str(shutil_bom),
                   "--dir", str(d / "h5"), "--semente-mestra", "1", "--relatorio", str(rel_t)])
        j = json.loads(rel_t.read_text(encoding="utf-8")) if rel_t.exists() else {}
        conferir("14n analisador trocado no meio do exame: reprova (saida 1), analisador_mudou_no_meio, hash certificado e o do bom.py lido",
                 r.returncode == 1 and j.get("analisador_mudou_no_meio") is True and j.get("analisador_sha256") == ex.sha(d / "bom.py")
                 and j.get("passou") is False, r.stderr[-200:])

        # ambiente mínimo, -I e argumentos posicionais vistos de dentro do analisador
        (d / "iso.py").write_text(
            "import sys,json,os\n"
            "ok = (sys.flags.isolated == 1 and set(os.environ) - {'__CF_USER_TEXT_ENCODING'} <= {'PATH','LANG'} and len(sys.argv) == 5 and 'PYTHONPATH' not in os.environ)\n"
            "json.dump({'rejeita_nulo':False,'zona':'Sucesso' if ok else 'Invalido','env':sorted(os.environ)},open(sys.argv[4],'w'))\n")
        prog_i = ex.Programa("analisador", d / "iso.py")
        os.environ["SEGREDO_DO_AMBIENTE"] = "1"
        os.environ["PYTHONPATH"] = str(mal)
        try:
            ji = ex.analisar(prog_i, ins, d / "dados-qualquer.dat", d / "iso.json")
        finally:
            os.environ.pop("SEGREDO_DO_AMBIENTE", None)
            os.environ.pop("PYTHONPATH", None)
        conferir("14o analisador roda com -I, so 4 argumentos posicionais e env minimo (so PATH e LANG; o __CF_USER_TEXT_ENCODING e injetado pelo macOS, nao pelo exame)", ji["zona"] == "Sucesso", str(ji))

        # o caminho normal, com o hash certo no config para analisador e simulador
        cK = cfg_com(cE, "cK", sha256_analisador=ex.sha(d / "bom.py"), sha256_simulador=ex.sha(d / "sim.py"))
        rel_k = d / "rel-k.json"
        r = rodar(base("nulo", "bom.py", "h6", cK, ["--semente-mestra", "1", "--relatorio", str(rel_k)]))
        j = json.loads(rel_k.read_text(encoding="utf-8")) if rel_k.exists() else {}
        conferir("14l caminho normal com os dois hashes certos: roda, passa (saida 0) e certifica os hashes de bom.py e sim.py",
                 r.returncode == 0 and j.get("analisador_sha256") == ex.sha(d / "bom.py")
                 and j.get("simulador_sha256") == ex.sha(d / "sim.py") and j.get("analisador_mudou_no_meio") is False, r.stderr[-200:])

        # 14p: com arquivo_analisador no config, --analisador é recusado; caminho fora da regra também
        cP = cfg_com(cE, "cP", arquivo_analisador="config/validar_parametros.py")
        r = rodar(base("nulo", "bom.py", "h7", cP, ["--semente-mestra", "1"]))
        conferir("14p config fixa arquivo_analisador: --analisador recusado (saida 2), nada roda",
                 r.returncode == 2 and "recusado" in r.stderr and not (d / "h7").exists(), r.stderr[-200:])
        cP2 = cfg_com(cE, "cP2", arquivo_analisador="../fora/analisador.py")
        r = rodar(["nulo", "--config", str(cP2), "--simulador", sim, "--dir", str(d / "h8"), "--semente-mestra", "1"])
        conferir("14p2 arquivo_analisador com '..': recusado (saida 2), nada roda",
                 r.returncode == 2 and "relativo" in r.stderr and not (d / "h8").exists(), r.stderr[-200:])

        # 14q: os insumos que o analisador recebe como argumentos
        (d / "insumo.py").write_text(
            "import sys,json,hashlib,os\n"
            "par, ass = open(sys.argv[1],'rb').read(), json.load(open(sys.argv[2]))\n"
            f"ok_par = hashlib.sha256(par).hexdigest() == {P_ins['config_sha256']!r}\n"
            "ok_ass = ass['round'] == 4321 and hashlib.sha256(bytes.fromhex(ass['signature'])).hexdigest() == ass['randomness'] and sorted(ass) == ['randomness','round','signature']\n"
            "so_leitura = not os.access(sys.argv[1], os.W_OK) and not os.access(sys.argv[2], os.W_OK)\n"
            "json.dump({'rejeita_nulo':False,'zona':'Sucesso' if (ok_par and ok_ass and so_leitura) else 'Invalido',"
            "'det':[ok_par, ok_ass, so_leitura]},open(sys.argv[4],'w'))\n")
        jq = ex.analisar(ex.Programa("analisador", d / "insumo.py"), ins, d / "dados-qualquer.dat", d / "insumo.json")
        conferir("14q analisador recebe a copia somente-leitura do config (sha = config_sha256) e a assinatura simulada (round = rodada_liberacao)",
                 jq["zona"] == "Sucesso", str(jq))

        # 14r: a chave da injeção cega não está no disco enquanto o analisador roda
        dk_r = d / "k-r"
        sent_chave, sent_hash = d / "sentinela-chave", d / "sentinela-hash"
        (d / "espia.py").write_text(
            "import sys,json,os\n"
            f"if os.path.exists({str(dk_r / 'chave-exame.json')!r}): open({str(sent_chave)!r},'w').write('viu')\n"
            f"if os.path.exists({str(dk_r / 'chave-exame.sha256')!r}): open({str(sent_hash)!r},'w').write('viu')\n"
            "json.dump({'rejeita_nulo':False,'zona':'Inconclusivo'},open(sys.argv[4],'w'))\n")
        cR = fazer_config(d, "cR", n_nulos=40, n_poder=3, min_cruz=0)
        rel_r = d / "rel-r.json"
        r = rodar(["poder", "--config", str(cR), "--simulador", sim, "--analisador", str(d / "espia.py"), "--dir", str(d / "h9"),
                   "--dir-chave", str(dk_r), "--relatorio", str(rel_r)])
        j = json.loads(rel_r.read_text(encoding="utf-8")) if rel_r.exists() else {}
        chave_ok = (dk_r / "chave-exame.json").exists() and ex.sha(dk_r / "chave-exame.json") == j.get("chave_sha256")
        conferir("14r chave so na memoria durante as analises: o analisador nao ve chave-exame.json (so o hash); a chave e gravada depois, com o hash do relatorio",
                 r.returncode in (0, 3) and not sent_chave.exists() and sent_hash.exists() and chave_ok, r.stderr[-200:])

        for nome, ok, det in testes_modelo(d):
            total += 1
            print(("ok   " if ok else "FALHA") + f" {nome}")
            if not ok:
                falhas.append(f"{nome}: {det}")
    if falhas:
        print("FALHOU:\n- " + "\n- ".join(falhas))
        sys.exit(1)
    print(f"PASSOU: {total} de {total}.")


if __name__ == "__main__":
    main()
