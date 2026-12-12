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
print("   d entre ciclos consecutivos, K ciclos; sob fonte ideal rho_hat(h) ~ N(0, 1/K) (Bartlett)")
print("   e K * R2_hat ~ qui-quadrado com 10 graus (R2 = 1 - variância de inovação / variância, lags 1 a 10)")
import random

SEMENTE = 20261212
RHO_MAX = P["calibracao"]["rho_lag1_ic_sup_max"]
R2_MAX = RHO_MAX ** 2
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
    p_lag = 1 - Phi(RHO_MAX / se - Z975)
    p_r2 = 1 - cdf_chi2_wh(R2_MAX * K, 10)
    print(f"   K = {K} ({dias} dia(s)): P(IC sup de um lag > {RHO_MAX}) = {p_lag:.1e}; "
          f"10 lags (união) <= {10 * p_lag:.1e}; P(R2_hat > {R2_MAX:.2f}) = {p_r2:.1e}")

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
    if any(r + Z975 / math.sqrt(K) > RHO_MAX for r in rho):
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
