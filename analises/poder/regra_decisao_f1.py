#!/usr/bin/env python3
"""Regra de decisão da F1 (Interfone v0): contas que sustentam o PM §3.6, §3.8 e §3.9.

Corrigido em 11/dez/2026 (contradição achada no teste S3): a decisão deixa de usar
"p oficial = o maior entre o p normal e o p dos time slides" e passa a usar
Z_dec = S / sqrt(V_dec), com V_dec = max(V_bin, V_SIL, V_rand, V_TS).

Rodada 1 da auditoria do S3 (11/dez/2026): a §7 passa a aplicar à injeção o fator
sqrt(1 + 4 eps^2 n / kappa) que a §5 já aplicava e confere o portão por Monte Carlo
com a V_dec completa; entram a §9 (parada opcional depois de espiar o Z, e o teto de
paradas sem causa automática) e a §10 (chance de cada zona por modelo e por kappa).

Rodada 2 da auditoria do S3 (11/dez/2026): a §9 passa a rotular também o teto total
de perdas (qualquer causa, 5% do plano), que fecha a porta lateral das lacunas com
causa automática; entra a §11 (injetor que mexe em ciclos não marcados: quanto Z ele
fabrica e por que a contagem de bits alterados por ciclo é exigida na abertura).
Os números das §1 a §10 não mudam: sementes e tarefas são as mesmas.

Rodada 3 da auditoria do S3 (11/dez/2026): os tetos de perda passam a ser contagens
absolutas de ciclos do calendário (1 por minuto, 14.400 no plano), e a §9 passa a
simular a parada com perdas concentradas nos braços primários (quem tem a chave sabe
o braço de cada ciclo). O argumento "pausar = parar" só vale se a decisão de perder um
ciclo não vê os bits desse ciclo; a §12 nova mostra o que acontece quando vê (descarte
seletivo, desenho antigo, com os bits em claro antes do selo) e quando não vê (desenho
novo: bloco cifrado com chave efêmera até o selo). O número de inversões da injeção vira
o inteiro k_inj = round(200 sqrt(kappa_hat)) (uma linha nova na §7). Mudam os números da
§9, que passa a usar o mesmo passeio para todas as janelas; as §1 a §8, §10 e §11 mantêm
sementes e resultados.

Rodada 4 da auditoria do S3 (11/dez/2026): a §12 ganha o descarte PREDITIVO. Quem conhece o
s do ciclo c no início dele e o d do último ciclo selado (em claro depois do selo) interrompe c
antes do selo quando s_c d_prev < -t; com deriva entre ciclos (AR(1), rho > 0), o passado prediz
d_c e o teto não limita o ganho. Entram: a estatística T = sum s_c d_prev(c) / sqrt(sum d_prev^2)
sobre os PEDIDO perdidos, que vai ao portão com limiar |T| >= 3 (PARAM["limiar_T_preditivo"]);
as linhas 'preditivo' (atacante que ignora o portão), 'ciente' (atacante que conhece o portão e
mantém |T| < 3; heurística, não ótima) e 'honesto' (perdas independentes de s: taxa de Inválido
por engano). A frase da §9 sobre incrementos "independentes da decisão" foi corrigida. k_inj passa
a round(200 sqrt(max(1, kappa_hat))), a fórmula de PM §3.8. Entra a §13 (cortes de energia no
teste de aceite: limite superior da chance de 'selo sem bloco' com zero falhas em N cortes).
As §1 a §11 mantêm sementes e resultados; na §12, as linhas antigas também.

Rodada 5 da auditoria do S3 (11/dez/2026; decisões do lead sobre os achados da rodada 4):
- a F1 fica SEM olhada intermediária (T-150 resolvida assim): todo registro é trancado para R_fim,
  e o alfa inteiro (0,005) vai para o teste final. A fronteira final passa a c_final = 2,576, o
  menor valor com três casas que mantém P(Z >= c) <= alfa (era 2,58 com a olhada em 4,0). Saem
  c_olhada e dias_ate_olhada; as §2, §5, §9 e §10 deixam de simular a olhada. A escala de 1 dia
  (M = 847) fica só como teste da estatística em amostra menor (§3 e §4), sem papel na decisão.
  Uma olhada pode voltar na F2, com desenho e gasto de alfa próprios;
- §12: o T passa a somar também os PERGUNTA perdidos com registro de sorteio (s = LSB(R*) xor
  polaridade, calculável na abertura), e d_prev passa a ser o d do último ciclo selado da FONTE
  FÍSICA (PEDIDO, PERGUNTA ou SILÊNCIO; o PRNG fica fora). A simulação passa a correr sobre o
  calendário inteiro (14.400 ciclos, os quatro braços, a deriva AR(1) por minuto), com as linhas
  'preditivo' (os dois braços), 'só PERGUNTA' (o ataque que escapava do T antigo), 'ciente',
  'invisível' (perdas antes da gravação do registro de sorteio, que o T não vê) e 'honesto';
- §14 nova: teto próprio para ciclos do calendário com lacre e sem registro de sorteio;
- §13: o teste dos 60 cortes passa a exigir também cadeia verificável (fsync do log a cada
  registro e regra de recuperação); só o texto muda.
Mudam os números das §2 a §5 e §8 a §12 (fronteira nova; §4 e §7 com as mesmas sementes).

Só biblioteca padrão. Semente declarada: 20261211.
Uso: python3 "analises/poder/regra_decisao_f1.py"            (completo, alguns minutos)
     python3 "analises/poder/regra_decisao_f1.py" --rapido   (Monte Carlo reduzido)

Parâmetros (estado em 12/dez/2026; a versão é a gravada no próprio arquivo): a fonte única
é config/parametros-porteiro.json (T-054). O dicionário PARAM abaixo fica só para reproduzir
a saída gravada em regra_decisao_f1.saida.txt. Das 22 chaves, 20 têm lugar no arquivo de
parâmetros (MAPA_PARAM em config/validar_parametros.py; o comentário de cada linha dá o bloco
e o status lá) e 2 só servem às contas deste script (PARAM_SO_SCRIPT: dias_escala_reduzida e
o kappa_hat FICTÍCIO do caso S3; o kappa_hat real é calibracao.kappa_hat, medido na T-060).
O config/validar_parametros.py lê este PARAM pelo ast, sem rodar o script, e confere as 20
chaves contra o arquivo a cada execução; um valor divergente, ou uma chave nova sem lugar no
MAPA_PARAM ou no PARAM_SO_SCRIPT, reprova a validação. Mudou um valor no arquivo de
parâmetros? Mude aqui também e rode o script de novo para regravar a saída.
"""
import math
import random
import sys
from multiprocessing import Pool

SEMENTE = 20261211
RAPIDO = "--rapido" in sys.argv

PARAM = {
    "n_bits_por_ciclo": 10**6,          # PM §3.2 passo 4; ciclo.n_bits_por_ciclo (decidido)
    "ciclos_por_dia": 1440,             # PM §3.2 (1 por minuto, 24 h); ciclo.ciclos_por_dia (decidido)
    "fracao_primario": 0.60,            # PM §3.3 (PEDIDO 30% + PERGUNTA 30%); bracos.fracao_primario (decidido)
    "fracao_silencio": 0.25,            # PM §3.3; bracos.fracao_silencio (decidido)
    "fracao_prng": 0.15,                # PM §3.3; bracos.fracao_prng (decidido)
    "dias_coleta": 10,                  # PM §3.6 / §3.10; calendario.dias_coleta (decidido)
    "dias_escala_reduzida": 1,          # só deste script (PARAM_SO_SCRIPT): teste da estatística em amostra menor (§3, §4); a F1 não tem olhada
    "fracao_injetada": 0.02,            # PM §3.8; tamanho.fracao_injetada (decidido)
    "eps_injecao": 2e-4,                # PM §3.8; injecao.eps_injecao (decidido)
    "c_final": 2.576,                   # PM §3.6 (rodada 5, sem olhada): menor c com 3 casas e P(Z >= c) <= alfa; regra_decisao.c_final (decidido)
    "alfa": 0.005,                      # PM §3.6; regra_decisao.alfa (decidido)
    "eps_fracasso": 1.5e-5,             # PM §3.9; regra_decisao.eps_fracasso (decidido)
    "eps_pear": 1e-4,                   # PM cabeçalho (referência PEAR); referencias_eps.eps_pear (decidido)
    "eps_portreg": 1e-5,                # PM cabeçalho (referência PortREG); referencias_eps.eps_portreg (decidido)
    "n_exp_nulos_exame": 5000,          # PM §3.8, T-157; exame_de_admissao.n_exp_nulos_exame (decidido)
    "fracao_teto_desvios": 0.01,        # PM §3.6 (regra das lacunas); tetos_perdas.fracao_teto_desvios (proposto; o dono decide, T-054)
    "fracao_teto_perdas": 0.05,         # PM §3.6 (qualquer causa); tetos_perdas.fracao_teto_perdas (proposto; o dono decide, T-054)
    "fracao_pedido": 0.30,              # PM §3.3; bracos.fracao_pedido (decidido)
    "fracao_marcados_pedido": 0.04,     # PM §3.8 / §7.1 item 2; bracos.fracao_marcados_pedido (decidido; igual a injecao.fracao_marcados_pedido)
    "kappa_hat": 1.0,                   # só deste script (PARAM_SO_SCRIPT): valor FICTÍCIO do caso S3; o real é calibracao.kappa_hat (T-060)
    "limiar_T_preditivo": 3.0,          # PM §3.9 (rodada 4): |T| >= 3 -> Inválido; portao_validade.limiar_T_preditivo (decidido)
    "teto_lacre_sem_sorteio": 5,        # PM §3.9 (rodada 5): ciclos com lacre e sem registro de sorteio (§14); tetos_perdas.teto_lacre_sem_sorteio (proposto; o dono decide, T-054)
}

# Rodada 3: contagens absolutas, sem arredondamento a escolher depois.
# Os tetos contam CICLOS DO CALENDÁRIO (1 por minuto, todos os braços), base fixa de 14.400.
SLOTS_PLANO = PARAM["ciclos_por_dia"] * PARAM["dias_coleta"]                     # 14400
TETO_DESVIOS = math.floor(PARAM["fracao_teto_desvios"] * SLOTS_PLANO)            # 144
TETO_PERDAS = math.floor(PARAM["fracao_teto_perdas"] * SLOTS_PLANO)              # 720
K_INJ = round(200 * math.sqrt(max(1.0, PARAM["kappa_hat"])))                   # 200 com kappa_hat <= 1 (PM §3.8)

n = PARAM["n_bits_por_ciclo"]
M_dia = round(PARAM["ciclos_por_dia"] * PARAM["fracao_primario"])          # 864
SIL_dia = round(PARAM["ciclos_por_dia"] * PARAM["fracao_silencio"])        # 360
M_plan = M_dia * PARAM["dias_coleta"]                                      # 8640
M_inj = round(M_plan * PARAM["fracao_injetada"])                           # 173
M_fim = M_plan - M_inj                                                     # 8467
# Escala reduzida de 1 dia: só para testar a estatística em amostra menor (§3, §4). Não decide nada.
M_1d_plan = M_dia * PARAM["dias_escala_reduzida"]
M_1d = M_1d_plan - round(M_1d_plan * PARAM["fracao_injetada"])            # 847
SIL_fim = SIL_dia * PARAM["dias_coleta"]
SIL_1d = SIL_dia * PARAM["dias_escala_reduzida"]


def sf(z):
    """P(N(0,1) >= z)."""
    return 0.5 * math.erfc(z / math.sqrt(2))


def cdf(z):
    return 1.0 - sf(z)


def inv_sf(p):
    lo, hi = -40.0, 40.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if sf(mid) > p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def binom_pmf(k, N, p):
    return math.exp(math.lgamma(N + 1) - math.lgamma(k + 1) - math.lgamma(N - k + 1)
                    + k * math.log(p) + (N - k) * math.log1p(-p))


def binom_cdf(k, N, p):
    return sum(binom_pmf(i, N, p) for i in range(0, k + 1))


def titulo(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# ---------------------------------------------------------------------------
# Monte Carlo do nulo: cada experimento gera d por ciclo (d = uns - n/2 já em
# unidades de sigma0 = sqrt(n/4)), alvos s iid ±1, e calcula as estatísticas.
# O efeito do microfone entra como cenário de variância (estacionária ou não).
# ---------------------------------------------------------------------------

def gera_d(r, M, cen, chamada):
    """d em unidades de sqrt(n/4). chamada=True para ciclos PEDIDO/PERGUNTA."""
    if cen == "A_ideal":
        return [r.gauss(0, 1) for _ in range(M)]
    if cen == "B_inflada_4x":
        return [r.gauss(0, 2) for _ in range(M)]
    if cen == "C_chamada_2x":
        sd = math.sqrt(2) if chamada else 1.0
        return [r.gauss(0, sd) for _ in range(M)]
    if cen == "D_estalos":
        return [r.gauss(0, 5) if r.random() < 0.01 else r.gauss(0, 1) for _ in range(M)]
    if cen in ("E_deriva_ar09", "F_bug_alvo_pares"):
        rho = 0.9
        x = r.gauss(0, 1)
        out = []
        for _ in range(M):
            x = rho * x + math.sqrt(1 - rho * rho) * r.gauss(0, 1)
            out.append(x)
        return out
    raise ValueError(cen)


def gera_s(r, M, cen):
    if cen == "F_bug_alvo_pares":
        # bug simulado: o alvo se repete em pares (derivação errada), não é iid
        s = []
        while len(s) < M:
            v = 1 if r.random() < 0.5 else -1
            s.extend([v, v])
        return s[:M]
    return [1 if r.random() < 0.5 else -1 for _ in range(M)]


def v_ts(d, s):
    """Média de S_k^2 sobre todos os deslocamentos circulares k = 1..M-1."""
    M = len(d)
    tot = 0.0
    for k in range(1, M):
        sk = s[k:] + s[:k]
        S = sum(a * b for a, b in zip(sk, d))
        tot += S * S
    return tot / (M - 1)


def experimento(args):
    """Devolve, para R experimentos nulos, as contagens de cruzamento."""
    cen, M, SIL, R, limiares, com_ts, semente = args
    r = random.Random(semente)
    cont = {nome: [0] * len(limiares) for nome in ("bin", "sil", "rand", "dec")}
    for _ in range(R):
        d = gera_d(r, M, cen, True)
        s = gera_s(r, M, cen)
        dsil = gera_d(r, SIL, cen, False)
        S = sum(a * b for a, b in zip(s, d))
        V_bin = float(M)                                  # M * n/4 em unidades de n/4
        V_sil = M * sum(x * x for x in dsil) / SIL
        V_rand = sum(x * x for x in d)
        V_dec = max(V_bin, V_sil, V_rand)
        if com_ts:
            V_dec = max(V_dec, v_ts(d, s))
        Z = {"bin": S / math.sqrt(V_bin), "sil": S / math.sqrt(V_sil),
             "rand": S / math.sqrt(V_rand), "dec": S / math.sqrt(V_dec)}
        for nome, z in Z.items():
            for j, c in enumerate(limiares):
                if z >= c:
                    cont[nome][j] += 1
    return cen, M, R, limiares, com_ts, cont


def poder_1d_com_ts(args):
    """Poder na escala reduzida de 1 dia com V_dec completo (inclui V_TS), sob efeito eps, contra c_final.
    Só mede quanto a V_TS custa em poder numa amostra pequena; a F1 não decide em 1 dia."""
    eps, M, SIL, R, semente = args
    r = random.Random(semente)
    mu = eps * n / math.sqrt(n / 4)        # deslocamento de d por ciclo, em unidades de sqrt(n/4)
    cruz = 0
    razao = []
    for _ in range(R):
        s = [1 if r.random() < 0.5 else -1 for _ in range(M)]
        d = [mu * si + r.gauss(0, 1) for si in s]
        dsil = [r.gauss(0, 1) for _ in range(SIL)]
        S = sum(a * b for a, b in zip(s, d))
        V_bin = float(M)
        V_sil = M * sum(x * x for x in dsil) / SIL
        V_rand = sum(x * x for x in d)
        V_t = v_ts(d, s)
        V_dec = max(V_bin, V_sil, V_rand, V_t)
        razao.append(V_dec / M)
        if S / math.sqrt(V_dec) >= PARAM["c_final"]:
            cruz += 1
    return eps, R, cruz, sum(razao) / len(razao)


def portao_mc(args):
    """Portão de validade nos ciclos injetados, com V_dec = max(V_bin, V_SIL, V_rand, V_TS).
    Unidades de sqrt(n/4); ruído com variância kappa; injeção escalada por sqrt(kappa)."""
    kappa, R, semente = args
    r = random.Random(semente)
    sd = math.sqrt(kappa)
    mu = PARAM["eps_injecao"] * math.sqrt(kappa) * n / math.sqrt(n / 4)
    z99 = inv_sf(0.005)
    soma_z, reprova = 0.0, 0
    for _ in range(R):
        s = [1 if r.random() < 0.5 else -1 for _ in range(M_inj)]
        d = [mu * si + r.gauss(0, sd) for si in s]
        dsil = [r.gauss(0, sd) for _ in range(SIL_fim)]
        S = sum(a * b for a, b in zip(s, d))
        V = max(float(M_inj), M_inj * sum(x * x for x in dsil) / SIL_fim,
                sum(x * x for x in d), v_ts(d, s))
        est, ep = S / M_inj, math.sqrt(V) / M_inj          # eps em unidades de sqrt(n/4)/n
        soma_z += S / math.sqrt(V)
        if not (est - z99 * ep > 0 and abs(est - mu) <= z99 * ep):
            reprova += 1
    return kappa, R, soma_z, reprova


def parada_diaria(args):
    """Nulo, sem olhada (rodada 5). Quem espia o Z no fim de cada um dos 10 dias para a coleta
    quando Z >= c_final, sem regra das lacunas.
    Vale só se a decisão de perder um ciclo não vê os bits do próprio ciclo (§12)."""
    R, semente = args
    r = random.Random(semente)
    c2 = PARAM["c_final"]
    hit = 0
    for _ in range(R):
        w, t = 0.0, 0.0
        for dia in range(1, PARAM["dias_coleta"] + 1):
            tn = dia / PARAM["dias_coleta"]
            w += r.gauss(0, math.sqrt(tn - t))
            t = tn
            if w / math.sqrt(t) >= c2:
                hit += 1
                break
    return R, hit


def parada_janelas(args):
    """Rodada 3 (sem olhada desde a rodada 5): o MESMO passeio para todas as janelas (números
    aleatórios comuns), para que alfa cresça com a janela em cada sorteio. Para cada janela b
    (ciclos primários), conta o passeio que cruza c_final em algum ciclo dos últimos b do plano."""
    janelas, R, semente = args
    r = random.Random(semente)
    c2 = PARAM["c_final"]
    bmax = max(janelas)
    t0 = 1 - bmax / M_fim
    dt = 1 / M_fim
    hits = {b: 0 for b in janelas}
    for _ in range(R):
        w = r.gauss(0, math.sqrt(t0))
        # guarda o ÚLTIMO ciclo da maior janela em que Z >= c_final; quem para ali deixa de coletar
        # 'falta' ciclos, e a janela b admite a parada se falta <= b.
        falta = bmax if w / math.sqrt(t0) >= c2 else None      # k = 0 é o início da maior janela
        sq = math.sqrt(dt)
        for k in range(1, bmax + 1):
            w += r.gauss(0, sq)
            if w / math.sqrt(t0 + k * dt) >= c2:
                falta = bmax - k
        if falta is not None:
            for b in janelas:
                if falta <= b:
                    hits[b] += 1
    return R, hits


def zonas_mc(args):
    """Chance de Sucesso, Fracasso e Inconclusivo, com EP de V_dec ~ (kappa + 4 eps^2 n). Sem olhada."""
    eps, kappa, R, semente = args
    r = random.Random(semente)
    c2, ef = PARAM["c_final"], PARAM["eps_fracasso"]
    N = M_fim * n
    sd = math.sqrt(kappa) / (2 * math.sqrt(N))
    infl = math.sqrt(max(1.0, kappa + 4 * eps * eps * n))
    ep = infl / (2 * math.sqrt(N))
    z95 = inv_sf(0.05)
    suc = fra = 0
    for _ in range(R):
        ef_ = eps + sd * r.gauss(0, 1)
        if ef_ / ep >= c2:
            suc += 1
        elif ef_ + z95 * ep < ef:
            fra += 1
    return eps, kappa, R, suc, fra


def descarte(args):
    """§12. Nulo, kappa 1. M_fim ciclos primários não injetados em ordem de tempo; cada um é
    PEDIDO com prob. ped/M_fim. Quem tem a chave conhece o s de todo PEDIDO antes dos bits.
    modo 'seletivo' (desenho antigo: bits legíveis antes do selo): descarta um PEDIDO quando
        s d < -t, com t tal que P(s d < -t) = K / ped, até K descartes.
    modo 'congela' (desenho novo: os bits do ciclo só ficam legíveis depois do selo): não vê o
        d do ciclo; descarta o ciclo, de qualquer braço primário, sempre que o Z corrente dos
        ciclos já selados for >= c_final (2,576), até K descartes.
    Z_dec final = S / sqrt(max(V_bin, V_SIL, V_rand)) (V_TS fora, por custo; ela só aumenta V_dec)."""
    modo, K, ped, R, semente = args
    r = random.Random(semente)
    c2 = PARAM["c_final"]
    t = inv_sf(K / ped) if K > 0 else float("inf")
    hit, soma_z = 0, 0.0
    for _ in range(R):
        S = Vr = 0.0
        m = usados = 0
        for _i in range(M_fim):
            e_ped = r.random() < ped / M_fim
            s_ = 1 if r.random() < 0.5 else -1
            d = r.gauss(0, 1)
            if usados < K:
                if modo == "seletivo" and e_ped and s_ * d < -t:
                    usados += 1
                    continue
                if modo == "congela" and m > 0 and S / math.sqrt(max(m, Vr)) >= c2:
                    usados += 1
                    continue
            S += s_ * d
            Vr += d * d
            m += 1
        Vs = m * sum(r.gauss(0, 1) ** 2 for _ in range(SIL_fim)) / SIL_fim
        z = S / math.sqrt(max(float(m), Vs, Vr))
        soma_z += z
        if z >= c2:
            hit += 1
    return modo, K, R, hit, soma_z


def descarte_preditivo(args):
    """§12 (rodada 4; calendário inteiro, T e d_prev novos na rodada 5). Nulo, kappa 1.
    Calendário: SLOTS_PLANO ciclos de 1 minuto, cada um PEDIDO, PERGUNTA, SILÊNCIO ou PRNG com as
    frações de PM §3.3; ~4% dos PEDIDO são marcados (injetados) e saem do primário (o efeito
    injetado fica fora desta conta). A deriva do microfone é AR(1) por minuto, coeficiente rho,
    variância 1; os ciclos da fonte física (PEDIDO, PERGUNTA, SILÊNCIO) leem d = x do minuto, e o
    PRNG não lê o microfone. d_prev(c) = d do último ciclo SELADO da fonte física antes de c (o PRNG
    fica fora). Um ciclo perdido não é selado e não muda d_prev. Quem decide conhece o s de cada
    primário (PEDIDO não marcado e PERGUNTA) no início do ciclo e não vê o d do próprio ciclo.
    modos:
      'preditivo'   perde primário quando s d_prev < -t, P(s d_prev < -t) = K/n_alvo, até K perdas;
      'so_pergunta' o mesmo só em PERGUNTA (P = K/n_perg): o ataque que o T da rodada 4 (só PEDIDO)
                    não via;
      'ciente'      conhece o portão (T novo): perde primário com |d_prev| >= a (P = 1,5 K/n_alvo),
                    aceitando os de s d_prev < 0 enquanto T fica >= -(limiar - 0,3) e os de
                    s d_prev > 0 só para abrir folga quando T < -(limiar - 0,8). Heurística;
      'invisivel'   como 'preditivo', mas interrompe ANTES da gravação do registro de sorteio, então
                    o T não vê a perda (só o teto de ciclos com lacre e sem registro, §14);
      'honesto'     perde cada primário com prob. K/n_alvo, sem olhar nada (perdas independentes de s).
    T     = sum s_c d_prev(c) / sqrt(sum d_prev(c)^2) sobre os PEDIDO não marcados e os PERGUNTA
            perdidos com registro de sorteio (rodada 5);
    T_ped = a mesma conta só sobre os PEDIDO (o T da rodada 4), para comparação."""
    modo, rho, K, R, semente = args
    r = random.Random(semente)
    c2, L = PARAM["c_final"], PARAM["limiar_T_preditivo"]
    f_ped = PARAM["fracao_pedido"]
    f_per = PARAM["fracao_primario"] - PARAM["fracao_pedido"]
    f_sil = PARAM["fracao_silencio"]
    f_marc = PARAM["fracao_marcados_pedido"]
    n_alvo = SLOTS_PLANO * (f_ped * (1 - f_marc) + f_per)
    n_perg = SLOTS_PLANO * f_per
    base = n_perg if modo == "so_pergunta" else n_alvo
    t_pred = inv_sf(K / base)
    a_cie = inv_sf(min(0.5, 0.75 * K / n_alvo))      # 2 sf(a) = 1,5 K/n_alvo
    p_hon = K / n_alvo
    inov = math.sqrt(1 - rho * rho)
    lim_ped, lim_per, lim_sil = f_ped, f_ped + f_per, f_ped + f_per + f_sil
    hit = flag = flag_ped = hit_passa = 0
    soma_z = 0.0
    for _ in range(R):
        x = r.gauss(0, 1)
        d_prev = None
        S = Vr = A = B = Ap = Bp = 0.0
        m = usados = 0
        for _i in range(SLOTS_PLANO):
            x = rho * x + inov * r.gauss(0, 1)
            u = r.random()
            if u >= lim_sil:                 # PRNG: não lê o microfone, não muda d_prev
                continue
            if u >= lim_per:                 # SILÊNCIO: selado, fonte física
                d_prev = x
                continue
            e_ped = u < lim_ped
            if e_ped and r.random() < f_marc:  # PEDIDO marcado: fora do primário, selado
                d_prev = x
                continue
            s_ = 1 if r.random() < 0.5 else -1
            perde = False
            if usados < K:
                if modo == "honesto":
                    perde = r.random() < p_hon
                elif d_prev is not None:
                    v = s_ * d_prev
                    if modo in ("preditivo", "invisivel"):
                        perde = v < -t_pred
                    elif modo == "so_pergunta":
                        perde = (not e_ped) and v < -t_pred
                    elif abs(d_prev) >= a_cie:
                        if v < 0:
                            perde = (A + v) / math.sqrt(B + d_prev * d_prev) >= -(L - 0.3)
                        else:
                            perde = B > 0 and A / math.sqrt(B) < -(L - 0.8)
            if perde:
                usados += 1
                if modo != "invisivel" and d_prev is not None:
                    A += s_ * d_prev
                    B += d_prev * d_prev
                    if e_ped:
                        Ap += s_ * d_prev
                        Bp += d_prev * d_prev
                continue
            S += s_ * x
            Vr += x * x
            m += 1
            d_prev = x
        Vs = m * sum(r.gauss(0, 1) ** 2 for _ in range(SIL_fim)) / SIL_fim
        z = S / math.sqrt(max(float(m), Vs, Vr))
        T = A / math.sqrt(B) if B > 0 else 0.0
        Tp = Ap / math.sqrt(Bp) if Bp > 0 else 0.0
        reprova = abs(T) >= L
        soma_z += z
        hit += z >= c2
        flag += reprova
        flag_ped += abs(Tp) >= L
        hit_passa += (z >= c2) and not reprova
    return modo, rho, K, R, hit, flag, flag_ped, hit_passa, soma_z


def main():
    c2, alfa = PARAM["c_final"], PARAM["alfa"]

    titulo("1. Tamanhos (conta própria a partir de PARAM)")
    print(f"ciclos primários por dia           = {M_dia}")
    print(f"ciclos primários planejados (10 d) = {M_plan}  -> bits = {M_plan * n:.3e}")
    print(f"ciclos injetados (2%)              = {M_inj}")
    print(f"ciclos primários sem injeção, fim  = {M_fim}  -> N = {M_fim * n:.3e} bits")
    print(f"escala reduzida de 1 dia (só teste da estatística, §3 e §4; a F1 não tem olhada) = {M_1d} ciclos")
    print(f"ciclos SILÊNCIO: 1 dia = {SIL_1d}, fim = {SIL_fim}")
    print(f"ciclos do calendário no plano = {SLOTS_PLANO}")

    titulo("2. Gasto de alfa (rodada 5: sem olhada; o alfa inteiro vai para o teste final)")
    z_exato = inv_sf(alfa)
    a2 = sf(c2)
    print(f"alfa pré-registrado = {alfa}; z_(1-alfa) exato = {z_exato:.5f}")
    print(f"fronteira final c = {c2} (menor valor com 3 casas e P(Z >= c) <= alfa): "
          f"P(Z >= {c2}) = {a2:.6f}  (<= {alfa}? {a2 <= alfa}); "
          f"com {c2 - 0.001:.3f}: {sf(c2 - 0.001):.6f} (<= {alfa}? {sf(c2 - 0.001) <= alfa})")
    print(f"referência, desenho anterior com olhada (c1 = 4,0; c2 = 2,58): "
          f"{sf(4.0):.3e} + {sf(2.58):.5f} = {sf(4.0) + sf(2.58):.5f}")
    r = random.Random(SEMENTE)
    R = 200000 if RAPIDO else 2000000
    hit = sum(1 for _ in range(R) if r.gauss(0, 1) >= c2)
    print(f"Monte Carlo do teste único ({R} sorteios, semente {SEMENTE}): "
          f"alfa = {hit / R:.5f} (EP {math.sqrt(hit / R * (1 - hit / R) / R):.5f})")

    titulo("3. Por que o p empírico dos time slides não decide")
    print("Menor p empírico com B time slides = 1/(B+1).")
    p_ = a2
    B10 = math.ceil((1 - p_) / (p_ * 0.1 ** 2))
    print(f"B para erro padrão relativo de 10% no p da fronteira final (p = {p_:.2e}): {B10}")
    print(f"deslocamentos circulares distintos disponíveis: fim = {M_fim - 1}; escala de 1 dia = {M_1d - 1}")
    print(f"-> o p empírico por deslocamento não alcança erro relativo de 10% na fronteira (faltam "
          f"{B10 - (M_fim - 1)} deslocamentos); decide só o Z_dec.")
    print(f"Referência para uma olhada futura (F2) com fronteira 4,0: B >= {math.ceil(1 / sf(4.0) - 1)} "
          f"só para o p mínimo alcançá-la.")
    print(f"Erro relativo de V_TS com todos os deslocamentos (aprox. sqrt(2/(M-1))): "
          f"1 dia = {math.sqrt(2 / (M_1d - 1)):.3f}, fim = {math.sqrt(2 / (M_fim - 1)):.3f}")

    titulo("4. Nulo por Monte Carlo: taxa de cruzamento (Z >= c) por estatística")
    print("bin  = S/sqrt(M n/4) (variância teórica)       sil = S/sqrt(V_SIL) (regra antiga, só SILÊNCIO)")
    print("rand = S/sqrt(sum d_i^2)                       dec = S/sqrt(max(V_bin, V_SIL, V_rand[, V_TS]))")
    lims = (2.0, c2, 3.0)
    print("Valores de referência N(0,1): "
          + ", ".join(f"P(Z>={c}) = {sf(c):.5f}" for c in lims))
    cens = ["A_ideal", "B_inflada_4x", "C_chamada_2x", "D_estalos", "E_deriva_ar09"]
    R_fim = 2000 if RAPIDO else 20000
    R_1d = 10000 if RAPIDO else 100000
    tarefas = []
    for i, cen in enumerate(cens):
        tarefas.append((cen, M_fim, SIL_fim, R_fim, lims, False, SEMENTE + 10 + i))
        tarefas.append((cen, M_1d, SIL_1d, R_1d, lims, False, SEMENTE + 30 + i))
    R_F = 300 if RAPIDO else 3000
    tarefas.append(("F_bug_alvo_pares", M_1d, SIL_1d, R_F, lims, True, SEMENTE + 50))
    tarefas.append(("A_ideal", M_1d, SIL_1d, R_F, lims, True, SEMENTE + 51))
    with Pool() as pool:
        res = pool.map(experimento, tarefas)
        pw = pool.map(poder_1d_com_ts,
                      [(PARAM["eps_pear"], M_1d, SIL_1d, 200 if RAPIDO else 1000, SEMENTE + 70)])
    for cen, M, R, lim, com_ts, cont in res:
        esc = "fim" if M == M_fim else "1 dia"
        print(f"\n[{cen}] escala {esc} (M = {M}), {R} experimentos nulos, V_TS na máx.: {'sim' if com_ts else 'não'}")
        for nome in ("bin", "sil", "rand", "dec"):
            taxas = ", ".join(f"Z>={c}: {cont[nome][j] / R:.5f}" for j, c in enumerate(lim))
            print(f"  {nome:5s} {taxas}")
    print("\nEP de uma taxa de 0,005 com 20.000 experimentos = "
          f"{math.sqrt(0.005 * 0.995 / 20000):.5f}; com 100.000 = {math.sqrt(0.005 * 0.995 / 100000):.5f}; "
          f"com 3.000 = {math.sqrt(0.005 * 0.995 / 3000):.5f}")

    titulo("5. Previsões e poder no teste final (aprox. normal; kappa = inflação da variância do microfone)")
    print(f"Z_esp = 2 eps sqrt(N/kappa) ; P(cruzar {c2}) = Phi(Z_esp - c sqrt(1 + 4 eps^2 n / kappa)); N = {M_fim * n:.3e}")
    for eps, nome in ((PARAM["eps_pear"], "PEAR 1e-4"), (PARAM["eps_portreg"], "PortREG 1e-5"),
                      (PARAM["eps_fracasso"], "fracasso 1,5e-5")):
        for kappa in (1, 2, 4):
            N = M_fim * n
            z = 2 * eps * math.sqrt(N / kappa)
            pc = cdf(z - c2 * math.sqrt(1 + 4 * eps * eps * n / kappa))
            print(f"  eps {nome:15s} kappa {kappa}: Z_esp = {z:5.2f}, P(Sucesso) = {pc:.3f}")
    for eps, R, cruz, rz in pw:
        print(f"  Monte Carlo com V_TS na máx., escala de 1 dia (eps = {eps}, {R} exp.): P(Z_dec >= {c2}) = "
              f"{cruz / R:.3f}; V_dec médio / (M n/4) = {rz:.4f}  (só mede o custo da V_TS; não decide)")

    titulo("6. Zona de Fracasso em Z (eps_sup < 1,5e-5, 95% unilateral, com V_dec)")
    for kappa in (1, 2, 4):
        se = math.sqrt(kappa) / (2 * math.sqrt(M_fim * n))
        zf = PARAM["eps_fracasso"] / se - inv_sf(0.05)
        print(f"  kappa {kappa}: EP(eps) = {se:.3e}; Fracasso <=> Z_dec < {zf:.3f}")
    print(f"  z_0,95 unilateral = {inv_sf(0.05):.4f}")
    print(f"  (Z_dec < {c2} em todos os casos: Sucesso e Fracasso não se sobrepõem.)")

    titulo("7. Injeção cega: tamanho e portão de validade")
    Ninj = M_inj * n
    se_inj = 1 / (2 * math.sqrt(Ninj))
    z_inj = PARAM["eps_injecao"] / se_inj
    print(f"ciclos injetados = {M_inj}, bits = {Ninj:.3e}, EP(eps) = {se_inj:.3e}, z esperado = {z_inj:.2f}")
    z99 = inv_sf(0.005)
    p_exclui0 = cdf(z_inj - z99)
    print(f"Portão: IC de 99% (bilateral, z = {z99:.4f}) do eps dos injetados contém 2e-4 e exclui 0")
    print(f"  P(IC exclui 0 | pipeline correto, kappa 1) = {p_exclui0:.4f}")
    print(f"  P(IC contém 2e-4 | pipeline correto) = 0.99 (cobertura nominal)")
    print(f"  P(portão reprova um pipeline correto) <= {1 - p_exclui0 + 0.01:.4f} (limite da união)")
    for kappa in (2, 4):
        print(f"  kappa {kappa}: z esperado = {z_inj / math.sqrt(kappa):.2f}; "
              f"P(exclui 0) = {cdf(z_inj / math.sqrt(kappa) - z99):.4f}")
    print("Com a V_dec (a V_rand e a V_TS dos injetados incluem o próprio efeito):")
    fat = math.sqrt(1 + 4 * PARAM["eps_injecao"] ** 2 * n)
    print(f"  fator sqrt(1 + 4 eps_inj^2 n / kappa) = {fat:.4f} (igual para todo kappa, "
          f"porque eps_inj = 2e-4 x sqrt(kappa))")
    print(f"  z esperado com V_dec = {z_inj / fat:.2f}")
    p_exc = cdf((z_inj / fat - z99) * fat)
    p_fora = 2 * sf(z99 * fat)
    print(f"  aprox. normal: P(IC não exclui 0) = {1 - p_exc:.4f}; P(IC não contém eps_inj) = {p_fora:.4f}; "
          f"P(reprova) <= {1 - p_exc + p_fora:.4f}")
    with Pool() as pool:
        rg = pool.map(portao_mc, [(k, 1250, SEMENTE + 200 + 10 * k + j) for k in (1, 4) for j in range(4)])
    for kappa in (1, 4):
        R = sum(x[1] for x in rg if x[0] == kappa)
        zs = sum(x[2] for x in rg if x[0] == kappa)
        rep = sum(x[3] for x in rg if x[0] == kappa)
        print(f"  Monte Carlo do portão com V_dec completa (kappa {kappa}, eps_inj escalado, {R} portões, "
              f"semente {SEMENTE}+200..): z médio = {zs / R:.2f}; reprova um pipeline correto = {rep / R:.4f} "
              f"(EP {math.sqrt(max(rep, 1) / R * (1 - rep / R) / R):.4f})")
    print("Inversões por ciclo marcado, inteiro fixado antes do selo, k_inj = round(200 sqrt(max(1, kappa_hat))):")
    print("  " + "; ".join(f"kappa_hat {kh}: k_inj = {round(200 * math.sqrt(max(1.0, kh)))}"
                           for kh in (0.8, 1.0, 1.3, 2.0, 4.0))
          + f"  (caso S3: kappa_hat = {PARAM['kappa_hat']}, k_inj = {K_INJ})")

    titulo("8. Exame de admissão (T-064 / T-157)")
    Nexp = PARAM["n_exp_nulos_exame"]
    a_proc = a2               # alfa do procedimento: só o teste final (rodada 5)
    lo = 0
    while binom_cdf(lo, Nexp, alfa) < 0.005:
        lo += 1
    hi = lo
    while binom_cdf(hi, Nexp, alfa) < 0.995:
        hi += 1
    print(f"{Nexp} experimentos nulos; intervalo binomial de 99% em alfa = {alfa}: {lo} a {hi} rejeições")
    print(f"  P(dentro | taxa real = {a_proc:.5f}) = {binom_cdf(hi, Nexp, a_proc) - binom_cdf(lo - 1, Nexp, a_proc):.3f}")
    print(f"  P(reprovar | taxa real = 2 alfa) = {1 - binom_cdf(hi, Nexp, 2 * alfa):.3f}")
    print(f"  P(reprovar | taxa real = 0,0025, analisador conservador demais) = {binom_cdf(lo - 1, Nexp, 0.0025):.3f}")
    se_f = 1 / (2 * math.sqrt(M_fim * n))
    eps_pod = (c2 + inv_sf(0.01)) * se_f
    print(f"Injeção de poder: eps com 99% de poder na final (kappa 1) = {eps_pod:.3e}")
    eps_pod_r = 2.7e-5
    pod = cdf(eps_pod_r / se_f - c2)
    print(f"  usando eps = 2,7e-5: poder = {pod:.4f}; P(>= 95 de 100 cruzam) = {1 - binom_cdf(94, 100, pod):.4f}")
    print(f"  se o pipeline perdesse metade do efeito (eps efetivo 1,35e-5): poder = {cdf(1.35e-5 / se_f - c2):.3f}; "
          f"P(>= 95 de 100) = {1 - binom_cdf(94, 100, cdf(1.35e-5 / se_f - c2)):.2e}")
    print("Cobertura do eps_sup: 100 arquivos com eps = 1,5e-5; quantos caem em Fracasso (esperado 5%)")
    k = 0
    while 1 - binom_cdf(k, 100, 0.05) > 0.01:
        k += 1
    print(f"  aceitar <= {k}: P(reprovar | cobertura correta) = {1 - binom_cdf(k, 100, 0.05):.4f}; "
          f"P(reprovar | 20% caem em Fracasso) = {1 - binom_cdf(k, 100, 0.20):.3f}")

    titulo("9. Parada opcional depois de espiar o Z (nulo; motivo da regra das lacunas)")
    # Rodada 3: janelas em ciclos primários. Perdas espalhadas por todos os braços tiram
    # ~60% de ciclos primários; quem tem a chave sabe o braço e pode concentrar as perdas
    # nos primários, e então a janela é o teto inteiro (pior caso). Rodada 5: sem olhada.
    esp = lambda c: math.floor(c * PARAM["fracao_primario"])
    janelas = {
        esp(TETO_DESVIOS): "teto dos desvios, perdas espalhadas",
        TETO_DESVIOS: "teto dos desvios, perdas concentradas nos primários",
        math.floor(0.02 * SLOTS_PLANO): "alternativa de 2%, concentradas",
        esp(TETO_PERDAS): "teto total, perdas espalhadas",
        TETO_PERDAS: "teto total, perdas concentradas nos primários",
    }
    print(f"tetos fixados como contagens: desvios <= {TETO_DESVIOS} ciclos do calendário "
          f"({PARAM['fracao_teto_desvios']:.0%} de {SLOTS_PLANO}); perdas totais <= {TETO_PERDAS} "
          f"({PARAM['fracao_teto_perdas']:.0%} de {SLOTS_PLANO})")
    with Pool() as pool:
        Rd, hd = pool.map(parada_diaria, [(50000 if RAPIDO else 200000, SEMENTE + 300)])[0]
        rj = pool.map(parada_janelas, [(sorted(janelas), 6250 if RAPIDO else 25000, SEMENTE + 320 + q)
                                       for q in range(8)])
    p = hd / Rd
    print(f"  sem regra, espia no fim de cada um dos 10 dias e para se Z >= {c2}: alfa = {p:.5f} "
          f"(EP {math.sqrt(p * (1 - p) / Rd):.5f}, {Rd} exp.)")
    R = sum(x[0] for x in rj)
    print(f"  com a regra (mesmo passeio para todas as janelas, {R} exp., semente {SEMENTE}+320..327):")
    for b in sorted(janelas):
        hit = sum(x[1][b] for x in rj)
        p = hit / R
        print(f"    parar sem invalidar só se faltarem <= {b} ciclos primários ({b / M_fim:.1%} de {M_fim}), "
              f"espiando a cada ciclo [{janelas[b]}]: alfa = {p:.5f} (EP {math.sqrt(p * (1 - p) / R):.5f})")
    print(f"  referência sem parada opcional: {a2:.5f}")
    print("  Esta conta supõe quem espia o Z (conhece o s dos ciclos passados) e d independente entre")
    print("  ciclos. Pausar e retomar não ganha mais que parar SÓ SE a decisão de perder o ciclo c não")
    print("  depende de s_c d_c. Isso vale (1) se quem decide não conhece s_c, que é o que a trava de")
    print("  tempo do drand garante durante a coleta (ninguém tem a chave; sem olhada, todo registro")
    print("  libera só em R_fim), ou (2) se, conhecendo s_c, o d_c não puder ser previsto pelos ciclos já")
    print("  selados. Com deriva entre ciclos (rho > 0) e s_c conhecido, o passado prediz d_c e a decisão")
    print("  deixa de ser independente: ver §12, linha 'preditivo'. Contra quem edita o log depois do")
    print("  selo, este limite também NÃO vale (§12).")

    titulo("10. Chance de cada zona por modelo e por kappa (aprox. normal, EP com V_dec; sem olhada)")
    tarefas = []
    for i, eps in enumerate((0.0, PARAM["eps_portreg"], PARAM["eps_fracasso"], PARAM["eps_pear"])):
        for kappa in (1, 2, 4):
            tarefas.append((eps, kappa, 50000 if RAPIDO else 200000, SEMENTE + 400 + 10 * i + kappa))
    with Pool() as pool:
        rz = pool.map(zonas_mc, tarefas)
    for eps, kappa, R, suc, fra in rz:
        print(f"  eps = {eps:.1e}, kappa {kappa}: P(Sucesso) = {suc / R:.3f}, P(Fracasso) = {fra / R:.3f}, "
              f"P(Inconclusivo) = {(R - suc - fra) / R:.3f}  ({R} sorteios)")
    print("  (o portão de validade e a regra das lacunas ficam fora desta conta: ela supõe o portão aprovado)")

    titulo("11. Injetor que mexe em ciclos não marcados (motivo da contagem de bits alterados)")
    k_inv = K_INJ                             # inversões por ciclo injetado: round(200 sqrt(kappa_hat)) = 200
    ped_plan = round(PARAM["ciclos_por_dia"] * PARAM["fracao_pedido"]) * PARAM["dias_coleta"]
    ped_nm = ped_plan - M_inj                 # PEDIDO não marcados, que ficam no primário

    def z_bug(k, M):
        """Z_dec quando k ciclos primários levam +k_inv em d na direção de s sem marca.
        V_dec = max(V_bin, V_rand); a V_rand inclui o próprio desvio (k_inv^2 por ciclo)."""
        S = k * k_inv
        V = max(M * n / 4, M * n / 4 + k * k_inv ** 2)
        return S / math.sqrt(V)

    print(f"PEDIDO planejados = {ped_plan}; marcados = {M_inj}; não marcados no primário = {ped_nm}")
    print(f"Bug 'injeta em todo PEDIDO, marca só os sorteados', kappa 1:")
    print(f"  fim: S = {ped_nm} x {k_inv:.0f} = {ped_nm * k_inv:.3e}; Z_dec = {z_bug(ped_nm, M_fim):.1f} "
          f"(com V_bin só: {ped_nm * k_inv / math.sqrt(M_fim * n / 4):.1f})")
    k = 0
    while z_bug(k, M_fim) < c2:
        k += 1
    print(f"  ciclos não marcados com +{k_inv:.0f} que bastam para Z_dec >= {c2} no fim: {k} "
          f"({k / ped_nm:.1%} dos PEDIDO não marcados)")
    print("  O portão das injeções não vê isso (olha só os marcados), e o exame de admissão roda sobre")
    print("  dados simulados, não sobre o daemon. Daí a contagem popcount(bruto antes XOR bruto depois) e o")
    print("  hash do bruto antes do injetor, no registro cifrado de fim de ciclo, conferidos na abertura:")
    print("  um único ciclo não marcado com contagem != 0 já torna o resultado Inválido (artefato).")

    titulo("12. Descarte de ciclos depois de os bits existirem (rodada 3; nulo, kappa 1, sem olhada)")
    ped_nm12 = round(PARAM["ciclos_por_dia"] * PARAM["fracao_pedido"]) * PARAM["dias_coleta"] - M_inj
    Ks = sorted({0, math.floor(0.6 * TETO_DESVIOS), TETO_DESVIOS, 200, math.floor(0.6 * TETO_PERDAS), TETO_PERDAS})
    R12 = 200 if RAPIDO else 1000
    tarefas = []
    for i, K in enumerate(Ks):
        for modo in ("seletivo", "congela"):
            tarefas += [(modo, K, ped_nm12, R12 // 4, SEMENTE + 500 + 20 * i + (10 if modo == "congela" else 0) + q)
                        for q in range(4)]
    with Pool() as pool:
        rd = pool.map(descarte, tarefas)
    agg = {}
    for modo, K, R, hit, sz in rd:
        a = agg.setdefault((modo, K), [0, 0, 0.0])
        a[0] += R
        a[1] += hit
        a[2] += sz
    print(f"{M_fim} ciclos primários não injetados, dos quais ~{ped_nm12} PEDIDO; SILÊNCIO = {SIL_fim}; "
          f"{R12} experimentos por linha; fronteira {c2}")
    for modo, rot in (("seletivo", "desenho antigo (bits legíveis antes do selo): descarta PEDIDO com s d < -t"),
                      ("congela", f"desenho novo (bits só depois do selo): descarta sem ver o d, quando Z corrente >= {c2}")):
        print(f"  {rot}")
        for K in Ks:
            R, hit, sz = agg[(modo, K)]
            p = hit / R
            print(f"    K = {K:4d} descartes: P(Z_dec >= {c2}) = {p:.3f} "
                  f"(EP {math.sqrt(max(p * (1 - p), 1 / R) / R):.3f}); Z_dec médio = {sz / R:.2f}")
    print("  Leitura: com os bits legíveis antes do selo, o teto limita só a parada; o descarte ciclo a")
    print("  ciclo fabrica um positivo dentro dos tetos. Com o bloco cifrado até o selo e d independente")
    print("  entre ciclos, a decisão de perder um ciclo não vê o d dele e o ganho cai ao da parada (§9).")
    print("  As duas linhas supõem que quem decide conhece o s (quebrou o cegamento). Quem EDITA o log")
    print("  depois do selo (apaga ciclos selados e refaz a cadeia) volta à linha 'seletivo'.")

    print()
    f_marc = PARAM["fracao_marcados_pedido"]
    f_per = PARAM["fracao_primario"] - PARAM["fracao_pedido"]
    n_alvo = SLOTS_PLANO * (PARAM["fracao_pedido"] * (1 - f_marc) + f_per)
    L = PARAM["limiar_T_preditivo"]
    print("Rodadas 4 e 5: descarte PREDITIVO (o s do ciclo e o d do último ciclo selado; deriva AR(1) por minuto)")
    print(f"  calendário inteiro: {SLOTS_PLANO} ciclos, braços 30/30/25/15, 4% dos PEDIDO marcados; "
          f"primários esperados ~{n_alvo:.0f}; d_prev = último ciclo selado da fonte física (sem PRNG)")
    print(f"  portão: T = sum s d_prev / sqrt(sum d_prev^2) sobre os PEDIDO não marcados e os PERGUNTA perdidos "
          f"com registro de sorteio; Inválido se |T| >= {L}. T_ped = o T da rodada 4 (só PEDIDO), para comparação")
    print(f"  referência N(0,1): P(|T| >= {L}) = {2 * sf(L):.4f}; "
          f"limite de Hoeffding, dados os d (vale para qualquer número de perdas): "
          f"{2 * math.exp(-L ** 2 / 2):.4f}")
    rhos = (0.05, 0.1, 0.2, 0.9)
    Kp = (TETO_DESVIOS, TETO_PERDAS)
    Kinv = (3, 5, 10, 20)
    tarefas = []
    for k, modo in enumerate(("preditivo", "ciente", "so_pergunta")):
        off = (700, 800, 1000)[k]
        for i, rho in enumerate(rhos):
            for j, K in enumerate(Kp):
                tarefas += [(modo, rho, K, R12 // 4, SEMENTE + off + 10 * i + 4 * j + q) for q in range(4)]
    for i, rho in enumerate((0.0, 0.9)):
        for j, K in enumerate((10, TETO_DESVIOS, TETO_PERDAS)):
            tarefas += [("honesto", rho, K, R12 // 4, SEMENTE + 900 + 20 * i + 4 * j + q) for q in range(4)]
    for i, rho in enumerate((0.2, 0.9)):
        for j, K in enumerate(Kinv):
            tarefas += [("invisivel", rho, K, R12 // 4, SEMENTE + 1100 + 20 * i + 4 * j + q) for q in range(4)]
    with Pool() as pool:
        rp = pool.map(descarte_preditivo, tarefas)
    aggp = {}
    for modo, rho, K, R, hit, flag, flag_ped, hp, sz in rp:
        a = aggp.setdefault((modo, rho, K), [0, 0, 0, 0, 0, 0.0])
        for idx, val in enumerate((R, hit, flag, flag_ped, hp, sz)):
            a[idx] += val

    def linhas(modo):
        for (mo, rho, K), (R, hit, flag, fped, hp, sz) in sorted(aggp.items()):
            if mo != modo:
                continue
            ep = lambda p: math.sqrt(max(p * (1 - p), 1 / R) / R)
            print(f"    rho = {rho:4.2f}, K = {K:3d}: P(Z_dec >= {c2}) = {hit / R:.3f} (EP {ep(hit / R):.3f}); "
                  f"P(|T| >= {L:.0f}) = {flag / R:.3f}; P(|T_ped| >= {L:.0f}) = {fped / R:.3f}; "
                  f"P(portão passa e Z_dec >= {c2}) = {hp / R:.3f} (EP {ep(hp / R):.3f}); "
                  f"Z_dec médio = {sz / R:.2f}  ({R} exp.)")

    for modo, rot in (("preditivo", "atacante que ignora o portão: perde primário (PEDIDO ou PERGUNTA) com s d_prev < -t"),
                      ("so_pergunta", "o mesmo só em PERGUNTA (achado da rodada 4: escapava do T só de PEDIDO)"),
                      ("ciente", "atacante que conhece o portão novo (heurística; o ótimo pode ganhar mais)"),
                      ("honesto", "perdas honestas, independentes de s (taxa de Inválido por engano)")):
        print(f"  {rot}")
        linhas(modo)
    print("  Teto aproximado do atacante que conhece o portão (conta normal, sem a mudança da V_rand): ele")
    print("  perde os K primários de maior |d_prev|, com sinais ajustados para T = -limiar; o ganho esperado")
    print("  em S é rho x limiar x sqrt(B), B = K x E[d^2 | |d| > a], P(|d| > a) = K/n_alvo:")
    for K in Kp:
        a_ = inv_sf(K / n_alvo / 2)
        phi = math.exp(-a_ * a_ / 2) / math.sqrt(2 * math.pi)
        B_ = K * (1 + a_ * phi / sf(a_))
        for rho in rhos:
            dz = rho * L * math.sqrt(B_) / math.sqrt(M_fim)
            print(f"    rho = {rho:4.2f}, K = {K:3d}: ganho em Z ~ {dz:.2f}; P(Z_dec >= {c2}) ~ {sf(c2 - dz):.3f}")
    print("  Leitura: com deriva, quem conhece o s no início do ciclo ganha sem ver os bits do ciclo, e os")
    print("  limites da §9 só valem com rho = 0. O T pega o atacante que ignora o portão, nos dois braços; o")
    print("  que conhece o portão ainda ganha, e o ganho cresce com rho. A barreira estrutural é que ninguém")
    print("  conheça o s durante a coleta (trava de tempo do drand, PM §7.1); o T é rede de segurança e só")
    print("  vê perdas posteriores à gravação do registro de sorteio (as anteriores: §14).")

    titulo("13. Cortes de energia no teste de aceite (zero 'selo sem bloco' em N cortes)")
    print("Com zero falhas em N cortes sorteados na janela gravação do bloco -> selo, o limite superior")
    print("unilateral de 95% da chance de 'selo sem bloco' por corte é p_sup = 1 - 0,05^(1/N).")
    for Nc in (10, 30, 60, 100):
        ps = 1 - 0.05 ** (1 / Nc)
        print(f"  N = {Nc:3d}: p_sup = {ps:.3f}; se a coleta tiver 5 cortes reais (exemplo), "
              f"P(algum selo sem bloco) <= {1 - (1 - ps) ** 5:.3f}")
    print("  O teste não prova p = 0: a proteção é o fsync(bloco) + fsync(diretório), a cópia redundante")
    print("  noutro dispositivo físico antes do selo e o fsync do log depois de cada registro (PM §7.1")
    print("  item 3); o teste confere que o código faz isso. Rodada 5: em cada um dos N cortes exige-se")
    print("  também cadeia verificável depois do reinício (regra de recuperação: trunca o registro final")
    print("  incompleto, registra o fato, e o ciclo vira perda comum). O mesmo limite p_sup vale para")
    print("  'cadeia que não verifica' por corte.")

    titulo("14. Ciclos com lacre e sem registro de sorteio (rodada 5: teto próprio)")
    tlacre = PARAM["teto_lacre_sem_sorteio"]
    print("Quem instrumenta o daemon lê o s logo depois do sorteio e pode interromper o ciclo antes de o")
    print("registro de sorteio ser gravado: a perda não tem registro e o T (§12) não a vê. Ganho desse ataque")
    print(f"('invisível'; conhece o s, usa d_prev, sem T; nulo, kappa 1, {R12} exp. por linha):")
    linhas("invisivel")
    print("Conta normal do ganho esperado (perde os K primários de s d_prev mais negativo; sem a mudança da")
    print("V_rand): ganho em S ~ rho x K x E[-s d_prev | s d_prev < -t], P(s d_prev < -t) = K/n_alvo:")
    for K in Kinv:
        t_ = inv_sf(K / n_alvo)
        gS = K * math.exp(-t_ * t_ / 2) / math.sqrt(2 * math.pi) / sf(t_)
        print("    K = %2d: " % K + "; ".join(
            f"rho = {rho:.1f}: ganho em Z ~ {rho * gS / math.sqrt(M_fim):.2f}, "
            f"P(Z_dec >= {c2}) ~ {sf(c2 - rho * gS / math.sqrt(M_fim)):.4f}" for rho in (0.2, 0.9)))
    print(f"Taxa honesta: a janela lacre -> registro de sorteio gravado (sorteio + tlock ~19 ms + fsync do log)")
    print("tem duração w; uma interrupção em instante uniforme no minuto cai nela com chance w/60 s.")
    print(f"Teto proposto: <= {tlacre} ciclos do calendário com lacre e sem registro de sorteio (mais -> Inválido).")
    for w in (0.1, 1.0):
        for n_int in (20, 100):
            p_w = w / 60
            p_ex = 1 - binom_cdf(tlacre, n_int, p_w)
            print(f"  w = {w:.1f} s, {n_int:3d} interrupções honestas na coleta: esperado {n_int * p_w:.3f} ciclos "
                  f"nessa condição; P(> {tlacre}) = {p_ex:.2e}")
    print("  (w e o número de interrupções são exemplos; w é medido no teste de aceite, T-058/T-059.)")


if __name__ == "__main__":
    main()
