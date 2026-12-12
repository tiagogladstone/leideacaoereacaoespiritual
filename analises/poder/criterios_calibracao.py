#!/usr/bin/env python3
"""Critérios de aceite da calibração do microfone (T-060), propostos antes da medida.

Proposta do metodologo-reg, 11/dez/2026, em resposta à rodada 1 da revisão de
config/parametros-porteiro.json (auditor-de-sinal). Sem Monte Carlo: só aproximação normal
e qui-quadrado (Wilson-Hilferty). Nenhuma semente.

Lê os parâmetros de config/parametros-porteiro.json (fonte única).

Seções:
  1. kappa_max: o que a F1 consegue decidir com kappa = 1, 2, 4, 6 e 8
     (Sucesso com o efeito do PEAR; Fracasso com eps = 0; Fracasso com eps = eps_portreg).
  2. kappa_min: chance de uma fonte ideal (kappa = 1) dar kappa_hat abaixo do corte,
     para tamanhos de calibração de 1 e 2 dias.
  3. lags 2 a 10 e memória longa (rodada 2 da revisão do arquivo): chance de uma fonte ideal
     reprovar pelo IC superior de cada lag <= 0,2 e pelo R^2 de previsão linear com os lags
     1 a 10 (Levinson-Durbin) <= 0,04 = 0,2^2; R^2 de processos que passam no lag 1 e têm
     memória longa. Monte Carlo pequeno com semente declarada: SEMENTE = 20261212.
  4. reconferência na coleta (rodada 6 da revisão do arquivo; proposta): estimativa pontual de cada
     lag de 1 a 10 e do R^2 sobre os pares de ciclos de fonte física da coleta (PEDIDO, PERGUNTA e
     SILENCIO) a h minutos um do outro, contra tetos calculados (portao_validade.
     autocorrelacao_coleta_limites); chance de reprovar com AR(1) rho = 0; 0,1; 0,148; 0,2; 0,3 e
     com memória longa. Monte Carlo com semente 20261214 (a da rodada 4, 20261213, ficou para trás
     junto com o desenho só com SILENCIO e IC, que reprovava uma fonte honesta).

Rodada 4: os tetos dos lags 2 a 10 e do R^2 passam a ser lidos do arquivo de parâmetros
(calibracao.rho_lags_2_10_ic_sup_max e calibracao.r2_previsao_lags_1_10_max); antes o script
usava o teto do lag 1 para os três.
Rodada 4, segunda parte: o Monte Carlo da seção 3 usa o IC da regra do arquivo, rho_hat(h) + 1,96 / sqrt(K - h),
que o validador passou a exigir; a conta analítica segue com 1/sqrt(K) (diferença < 2e-4 em K = 1.440).
Uso: python3 "analises/poder/criterios_calibracao.py"
"""
import json
import math
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
P = json.loads((RAIZ / "config" / "parametros-porteiro.json").read_text(encoding="utf-8"))


def Phi(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))


n = P["ciclo"]["n_bits_por_ciclo"]
M = P["tamanho"]["ciclos_primarios_sem_injecao"]
N = M * n
cf = P["regra_decisao"]["c_final"]
z95 = P["regra_decisao"]["z_eps_sup"]
eps_f = P["regra_decisao"]["eps_fracasso"]
eps_pear = P["referencias_eps"]["eps_pear"]
eps_port = P["referencias_eps"]["eps_portreg"]

print("1. kappa_max: decisões possíveis na F1 conforme kappa (N = %.4e bits; aprox. normal)" % N)
print("   EP(eps) = sqrt(kappa) / (2 sqrt(N)); Fracasso <=> eps_hat + %.3f EP < %.1e" % (z95, eps_f))
for kappa in (1, 2, 4, 6, 8):
    ep = math.sqrt(kappa) / (2 * math.sqrt(N))
    z_pear = eps_pear / ep
    z_fr = eps_f / ep - z95          # Fracasso <=> Z_dec < z_fr
    p_suc_pear = 1 - Phi(cf - z_pear)
    p_fr_0 = Phi(z_fr)
    p_fr_port = Phi(z_fr - eps_port / ep)
    print(f"   kappa {kappa}: Z_esp(PEAR) = {z_pear:5.1f}, P(Sucesso | PEAR) = {p_suc_pear:.4f}; "
          f"Fracasso <=> Z_dec < {z_fr:6.3f}; P(Fracasso | eps = 0) = {p_fr_0:.3f}; "
          f"P(Fracasso | eps = 1e-5) = {p_fr_port:.3f}")

print()
print("2. kappa_min: P(kappa_hat < corte | kappa = 1), kappa_hat = média de d^2 / (n/4) em K ciclos")
print("   (d gaussiano independente; K * kappa_hat ~ qui-quadrado com K graus; Wilson-Hilferty)")


def cdf_chi2_wh(x, k):
    z = ((x / k) ** (1 / 3) - (1 - 2 / (9 * k))) / math.sqrt(2 / (9 * k))
    return Phi(z)


for corte in (0.8, 0.9):
    for dias in (1, 2):
        K = dias * P["ciclo"]["ciclos_por_dia"]
        print(f"   corte {corte}: K = {K} ciclos ({dias} dia(s) de calibração): P = {cdf_chi2_wh(corte * K, K):.2e}")


print()
print("3. lags 2 a 10 e memória longa: critérios propostos para a calibração (T-060)")
print("   d entre ciclos consecutivos, K ciclos; sob fonte ideal rho_hat(h) ~ N(0, 1/K) (Bartlett);")
print("   IC sup = rho_hat(h) + 1,96 / sqrt(K - h) (regra_rho_lag1_ic_sup; a conta analítica abaixo usa 1/sqrt(K))")
print("   e K * R2_hat ~ qui-quadrado com 10 graus (R2 = 1 - variância de inovação / variância, lags 1 a 10)")
import random

SEMENTE = 20261212
RHO_MAX = P["calibracao"]["rho_lag1_ic_sup_max"]              # teto do lag 1
RHO_MAX_L = P["calibracao"]["rho_lags_2_10_ic_sup_max"]        # teto de cada lag de 2 a 10
R2_MAX = P["calibracao"]["r2_previsao_lags_1_10_max"]          # teto do R^2 de previsão, lags 1 a 10
print(f"   tetos lidos do arquivo: lag 1 <= {RHO_MAX}; lags 2 a 10 <= {RHO_MAX_L}; R2 <= {R2_MAX}")
Z975 = 1.959964


def levinson_r2(rho):
    """R^2 do melhor preditor linear com len(rho) lags, a partir das autocorrelações (Levinson-Durbin)."""
    phi, v = [], 1.0
    for k in range(1, len(rho) + 1):
        num = rho[k - 1] - sum(phi[j] * rho[k - 2 - j] for j in range(k - 1))
        a = num / v
        phi = [phi[j] - a * phi[k - 2 - j] for j in range(k - 1)] + [a]
        v *= (1 - a * a)
        if v <= 0:
            return 1.0
    return 1 - v


for dias in (1, 2):
    K = dias * P["ciclo"]["ciclos_por_dia"]
    se = 1 / math.sqrt(K)
    p_lag1 = 1 - Phi(RHO_MAX / se - Z975)
    p_lag = 1 - Phi(RHO_MAX_L / se - Z975)
    p_r2 = 1 - cdf_chi2_wh(R2_MAX * K, 10)
    print(f"   K = {K} ({dias} dia(s)): P(IC sup do lag 1 > {RHO_MAX}) = {p_lag1:.1e}; P(IC sup de um lag de 2 a 10 > {RHO_MAX_L}) = {p_lag:.1e}; "
          f"10 lags (união) <= {p_lag1 + 9 * p_lag:.1e}; P(R2_hat > {R2_MAX:.2f}) = {p_r2:.1e}")

rng = random.Random(SEMENTE)
K, REP = P["ciclo"]["ciclos_por_dia"], 400
falha_lag = falha_r2 = 0
r2s = []
for _ in range(REP):
    x = [rng.gauss(0, 1) for _ in range(K)]
    m = sum(x) / K
    y = [v - m for v in x]
    c0 = sum(v * v for v in y)
    rho = [sum(y[i] * y[i + h] for i in range(K - h)) / c0 for h in range(1, 11)]
    # IC sup = rho_hat(h) + 1,96 / sqrt(K - h), a regra de calibracao.regra_rho_lag1_ic_sup (rodada 4)
    ic = [r + Z975 / math.sqrt(K - h) for h, r in enumerate(rho, 1)]
    if ic[0] > RHO_MAX or any(x > RHO_MAX_L for x in ic[1:]):
        falha_lag += 1
    r2 = levinson_r2(rho)
    r2s.append(r2)
    if r2 > R2_MAX:
        falha_r2 += 1
r2s.sort()
print(f"   Monte Carlo (fonte ideal, K = {K}, {REP} séries, semente {SEMENTE}): reprovam pelo lag {falha_lag}, "
      f"pelo R2 {falha_r2}; R2_hat mediano {r2s[REP // 2]:.4f}, quantil 99% {r2s[int(0.99 * REP)]:.4f} "
      f"(qui-quadrado/K: média {10 / K:.4f})")

print("   R2 verdadeiro de processos de referência (o T do portão só usa o lag 1):")
for nome, rho in (("AR(1) rho = 0,2", [0.2 ** h for h in range(1, 11)]),
                  ("AR(1) rho = 0,1", [0.1 ** h for h in range(1, 11)]),
                  ("autocorrelação 0,07 constante nos lags 1 a 10", [0.07] * 10),
                  ("autocorrelação 0,05 constante nos lags 1 a 10", [0.05] * 10),
                  ("autocorrelação 0,10 constante nos lags 1 a 10", [0.10] * 10)):
    r2 = levinson_r2(rho)
    print(f"     {nome}: R2 = {r2:.4f} (correlação do melhor preditor = {math.sqrt(r2):.3f}); "
          f"passa no lag 1 com K = 1440 se rho_1 + {Z975 / math.sqrt(1440):.3f} <= {RHO_MAX}: {rho[0] + Z975 / math.sqrt(1440) <= RHO_MAX}; "
          f"passa no R2: {r2 <= R2_MAX}")


print()
print("4. reconferência da autocorrelação na coleta (rodada 6; proposta, portao_validade.autocorrelacao_coleta)")
print("   Desenho: estimativa pontual com teto calculado, sobre o d de TODOS os ciclos válidos de fonte física")
print("   (PEDIDO, inclusive os marcados, PERGUNTA e SILENCIO; PRNG fora). Os alvos s são independentes entre ciclos,")
print("   então um sinal real não tem média nos produtos d_k d_(k+h) e só aumenta o denominador (puxa rho_hat para 0).")
print("   rho_hat(h) = média de (d_k - d_bar)(d_(k+h) - d_bar) nos pares com os dois ciclos no conjunto / média de (d - d_bar)^2")
print("   no conjunto, d_bar = média de d no conjunto (centrado, como na seção 3 e na calibração).")
print("   Requisito: (a) fonte que passou na calibração com a autocorrelação no maior valor pontual que a calibração aceita")
print("   reprova na coleta com chance <= 1%; (b) deriva para rho >= 0,2 reprova com chance alta.")
import operator

LIM = P["portao_validade"]["autocorrelacao_coleta_limites"]
K_CAL = P["ciclo"]["ciclos_por_dia"]                       # calibracao.formato_autocorrelacao: K = 1440 exatamente
FIS = 1 - P["bracos"]["fracao_prng"]                       # fração de ciclos de fonte física
PERDA_MAX = P["tetos_perdas"]["fracao_teto_perdas"]


def inv_sf(p):
    lo, hi = -40.0, 40.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if 1 - Phi(mid) > p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


rho_cal_max = RHO_MAX - 1.96 / math.sqrt(K_CAL - 1)
slots = P["calendario"]["ciclos_calendario"]
pares_min = math.floor((slots - 10) * (FIS * (1 - PERDA_MAX)) ** 2)
z_col = inv_sf(LIM["alfa_falso_alarme"] / LIM["n_testes"])
teto_rho = rho_cal_max + z_col / math.sqrt(pares_min)
FM = LIM["fator_memoria"]
teto_r2 = R2_MAX + 10 / pares_min + z_col * FM * 2 * math.sqrt(R2_MAX) / math.sqrt(pares_min)
print(f"   rho_cal_max = {RHO_MAX} - 1,96 / sqrt({K_CAL} - 1) = {rho_cal_max:.4f} (maior rho_hat que a calibração aceita no lag 1)")
print(f"   pares_min = floor(({slots} - 10) x ({FIS:.2f} x (1 - {PERDA_MAX}))^2) = {pares_min} (com o teto de perdas; sem perdas: "
      f"{math.floor((slots - 10) * FIS ** 2)}; só SILENCIO, desenho da rodada 4: {math.floor((slots - 10) * (P['bracos']['fracao_silencio'] * (1 - PERDA_MAX)) ** 2)})")
print(f"   z_coleta = z(1 - {LIM['alfa_falso_alarme']} / {LIM['n_testes']}) = {z_col:.4f} (Bonferroni: 10 lags + R2)")
print(f"   teto_rho = rho_cal_max + z_coleta / sqrt(pares_min) = {teto_rho:.4f} (arquivo: {LIM['teto_rho']})")
print(f"   teto_r2 = r2_max + 10 / pares_min + z_coleta x fator_memoria x 2 sqrt(r2_max) / sqrt(pares_min) = {teto_r2:.4f} "
      f"(fator_memoria = {FM}; arquivo: {LIM['teto_r2']})")
assert abs(round(teto_rho, 4) - LIM["teto_rho"]) < 1e-12 and abs(round(teto_r2, 4) - LIM["teto_r2"]) < 1e-12, "tetos do arquivo fora da fórmula"
assert LIM["pares_min"] == pares_min and abs(round(z_col, 4) - LIM["z_coleta"]) < 1e-12, "pares_min ou z_coleta fora da fórmula"

print("   Aproximação normal, AR(1), lag 1 (Bartlett: dp(rho_hat) = sqrt(1 - rho^2) / sqrt(pares_min)):")
for rho in (0.0, 0.1, rho_cal_max, 0.2, 0.3):
    dp = math.sqrt(1 - rho ** 2) / math.sqrt(pares_min)
    print(f"     rho = {rho:.3f}: P(rho_hat(1) > teto_rho) = {1 - Phi((LIM['teto_rho'] - rho) / dp):.2e}")


def lim_sup_95(k, n):
    """Limite superior unilateral de 95% (Clopper-Pearson) para k sucessos em n."""
    lo, hi = k / n, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        cdf = sum(math.comb(n, i) * mid ** i * (1 - mid) ** (n - i) for i in range(k + 1))
        if cdf > 0.05:
            lo = mid
        else:
            hi = mid
    return hi


SEMENTE_COLETA = 20261214   # semente nova da rodada 6 (a da rodada 4 era 20261213)
rng = random.Random(SEMENTE_COLETA)
mul = operator.mul


def gera_ar1(rho):
    d, x, s = [], rng.gauss(0, 1), math.sqrt(1 - rho ** 2)
    for _ in range(slots):
        x = rho * x + s * rng.gauss(0, 1)
        d.append(x)
    return d


def gera_lenta(a, phi=0.99):
    """Ruído branco mais componente lenta AR(1) com coeficiente phi por minuto: rho(h) = a * phi^h (memória longa)."""
    d, u, s = [], rng.gauss(0, 1), math.sqrt(1 - phi ** 2)
    for _ in range(slots):
        u = phi * u + s * rng.gauss(0, 1)
        d.append(math.sqrt(1 - a) * rng.gauss(0, 1) + math.sqrt(a) * u)
    return d


def coleta(d, perdas):
    """Aplica o conjunto (fonte física válida) e a regra; devolve (reprova pelo lag, reprova pelo R2, rho_hat(1), R2_hat)."""
    p_in = FIS * (1 - perdas)
    m = [1.0 if rng.random() < p_in else 0.0 for _ in range(slots)]
    n_c = sum(m)
    d_bar = sum(map(mul, d, m)) / n_c
    x = [(v - d_bar) * w for v, w in zip(d, m)]
    m2 = sum(map(mul, x, x)) / n_c
    rho = [sum(map(mul, x, x[h:])) / sum(map(mul, m, m[h:])) / m2 for h in range(1, 11)]
    return max(rho) > LIM["teto_rho"], levinson_r2(rho) > LIM["teto_r2"], rho[0], levinson_r2(rho)


def a_no_limite(phi):
    """a com R2(a * phi^h, h = 1..10) = r2_max: memória longa no limite do R2 que a calibração aceita."""
    lo_a, hi_a = 0.0, 0.5
    for _ in range(60):
        mid = (lo_a + hi_a) / 2
        if levinson_r2([mid * phi ** h for h in range(1, 11)]) < R2_MAX:
            lo_a = mid
        else:
            hi_a = mid
    return lo_a


a_lim, a_lim_999 = a_no_limite(0.99), a_no_limite(0.999)
REP_C = 1000
cenarios = [("AR(1) rho = 0", lambda: gera_ar1(0.0)), ("AR(1) rho = 0,1", lambda: gera_ar1(0.1)),
            (f"AR(1) rho = {rho_cal_max:.3f} (limite da calibração)", lambda: gera_ar1(rho_cal_max)),
            ("AR(1) rho = 0,2", lambda: gera_ar1(0.2)), ("AR(1) rho = 0,3", lambda: gera_ar1(0.3)),
            (f"memória longa phi = 0,99 (~100 min), a = {a_lim:.4f} (R2 = {R2_MAX}, limite da calibração)", lambda: gera_lenta(a_lim)),
            (f"memória muito longa phi = 0,999 (~17 h), a = {a_lim_999:.4f} (R2 = {R2_MAX}; fora da garantia)", lambda: gera_lenta(a_lim_999, 0.999)),
            ("memória longa phi = 0,99, a = 0,2 (R2 = %.3f)" % levinson_r2([0.2 * 0.99 ** h for h in range(1, 11)]), lambda: gera_lenta(0.2))]
print(f"   Monte Carlo: {REP_C} coletas por cenário, {slots} slots, perdas independentes no teto ({PERDA_MAX:.0%}), semente {SEMENTE_COLETA}")
for nome, gera in cenarios:
    res = [coleta(gera(), PERDA_MAX) for _ in range(REP_C)]
    n_lag = sum(1 for a, _, _, _ in res if a)
    n_r2 = sum(1 for _, b, _, _ in res if b)
    n_alg = sum(1 for a, b, _, _ in res if a or b)
    med = sorted(r for _, _, r, _ in res)[REP_C // 2]
    med_r2 = sorted(r for _, _, _, r in res)[REP_C // 2]
    print(f"     {nome}: reprovam pelo lag {n_lag}, pelo R2 {n_r2}, por algum {n_alg} de {REP_C} "
          f"(P = {n_alg / REP_C:.3f}; limite sup. 95% {lim_sup_95(n_alg, REP_C):.4f}); rho_hat(1) mediano {med:.3f}; R2_hat mediano {med_r2:.4f}")
print("   Leitura: a garantia de <= 1% vale para memória curta (AR) e para memória longa de até ~100 minutos no limite da")
print("   calibração; com memória de horas (phi = 0,999) a estimativa de um dia de calibração e a da coleta oscilam demais,")
print("   e a fonte pode reprovar na coleta com chance acima de 1% (linha 'fora da garantia'): é uma fonte que deriva na escala")
print("   de horas, que a calibração de um dia não caracteriza.")
