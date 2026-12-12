#!/usr/bin/env python3
"""Validador da fonte única de parâmetros do Porteiro (T-054).

Confere config/parametros-porteiro.json:
  1. estrutura: cada bloco com _fonte e _status válido; tipos e faixas;
  2. travas: cada campo com status decidido tem de ter a mesma impressão digital (SHA-256 do JSON
     canônico, 16 hex) guardada em TRAVAS, o status de cada bloco e campo tem de bater com
     STATUS_REF e o conjunto de chaves de cada bloco com CHAVES_REF. Mudar uma regra decidida,
     promover um item a decidido, acrescentar ou tirar um campo ou um bloco reprova até que as
     travas sejam atualizadas aqui (--imprimir-travas) e a versão suba;
  3. regras escritas que fabricariam positivo, esconderiam sinal ou quebrariam o cegamento, com
     mensagem própria (zonas, portão, V_dec e os conjuntos de cada variância, alvo, injeção,
     calibração, exame, abertura, painel, fonte, fsync). Esta camada vale sem as travas: o teste
     de mutações roda cada mutação marcada "sentido" também com as travas desligadas, porque o
     --imprimir-travas regrava qualquer texto;
  4. consistência interna: frações, tamanhos, tetos, fronteira 2,576 <-> alfa 0,005 (math.erfc),
     k_inj pela fórmula, faixa de aceite da calibração, rodada de liberação pela gênese e pelo
     período (quando há data), hash da cadeia drand recomputado a partir da chave pública,
     orçamento do ciclo (frescor de R0 e prazos do tlock), cortes dos health tests, intervalos
     binomiais do exame de admissão;
  5. concordância com analises/poder/regra_decisao_f1.saida.txt (lê o texto) e com o dicionário
     PARAM de analises/poder/regra_decisao_f1.py (lê pelo ast; não roda o script);
  6. teste de mutações: aplica mutações conhecidas a cópias do arquivo e exige que cada uma reprove
     (todas com as travas; as marcadas "sentido" também sem as travas);
  7. lista os itens que não estão "decidido". Só os campos de SO_NO_DIA podem ficar como
     definido_no_selo.

Modos:
  python3 config/validar_parametros.py [arquivo.json]               consistência + mutações
  python3 config/validar_parametros.py --pre-selo [arquivo.json]    idem, e reprova se restar null
        ou qualquer campo que não esteja decidido, salvo os de SO_NO_DIA, que ficam definido_no_selo
        e preenchidos (exigido antes do /selar --tipo parametros)
  python3 config/validar_parametros.py --imprimir-travas [arquivo]  imprime TRAVAS e STATUS_REF
        atuais para colar neste arquivo, depois de uma mudança intencional (subir a versão)

Código de saída: 0 se consistente (no modo normal, itens pendentes só geram aviso); 1 se há erro.
Só biblioteca padrão.
"""
import ast
import copy
import hashlib
import json
import math
import re
import struct
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "analises" / "poder" / "regra_decisao_f1.saida.txt"
SCRIPT_PODER = RAIZ / "analises" / "poder" / "regra_decisao_f1.py"
STATUS = {"decidido", "proposto", "pendente_verificacao", "definido_no_selo"}
CAMPOS_TRAVA = ["cadeia", "genese_unix", "periodo_s", "rodada_liberacao"]  # .claude/skills/abrir-lacre/abrir_lacre.py

# Valores fixados no Plano Mestre que não podem depender só do JSON.
CADEIA_PM = "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971"  # PM §7.1 item 1
DESLOCAMENTO_PM = 20  # PM §3.2 passo 1 (R* = R0 + 20); muda só se a T-149 decidir outro valor
NUNCA_MOSTRA_MIN = {"Z", "S", "d assinado", "condição", "direção", "polaridade", "marca de injeção"}  # PM §3.8, §7.1 item 6
KAPPA_MAX_PM = 4.0  # PM §3.9: as tabelas de chances vão até kappa = 4
RHO_MAX_PM = 0.2  # PM §3.6 e §7.1: com rho <= 0,2 o atacante que conhece o portão fica em alfa <= 0,010
MIN_CRUZAM_PM = 95  # PM §3.8: >= 95 de 100 arquivos cruzam a fronteira no teste de poder
DEFASAGEM_MTP_MAX_S = 7200  # ots._nota (BIP 113: MTP ~1 h atrás do tempo real); a T-149 confere
REGISTROS_TLOCK_POR_CICLO = 2  # ciclo.ordem_do_ciclo: registro de sorteio e registro de fim de ciclo
# Os únicos campos que podem ficar como definido_no_selo: o valor só existe no dia (rodada 2 da revisão).
SO_NO_DIA = {
    "calibracao.kappa_hat", "calibracao.h_min_por_bit", "calibracao.autocorrelacao_d_entre_ciclos",
    "calibracao.rho_lag1_ic_sup", "injecao_valores.k_inj", "injecao_valores.eps_inj",
    "calendario_datas.inicio_coleta_unix", "calendario_datas.fim_coleta_unix",
    "trava_de_tempo.rodada_liberacao", "persistencia.caminho_log", "rodada_alvo.prova_do_horario_do_selo",
    "banco_chamadas.sha256_banco", "exame_de_admissao_comandos.comando_simulador",
    "exame_de_admissao_comandos.comando_analisador", "exame_de_admissao_comandos.arquivo_analisador",
    "exame_de_admissao_comandos.sha256_analisador",
}
FSYNC_LOG_MIN = {"lacre", "sorteio", "selo"}  # PM §7.1 item 3 passo c
CENARIOS_ESTRESSE = ["B_inflada_4x", "C_chamada_2x", "D_estalos", "E_deriva_ar09", "F_bug_alvo_pares"]

# PARAM do script de poder -> caminho no JSON. Chaves só do script ficam em PARAM_SO_SCRIPT.
MAPA_PARAM = {
    "n_bits_por_ciclo": "ciclo.n_bits_por_ciclo",
    "ciclos_por_dia": "ciclo.ciclos_por_dia",
    "fracao_primario": "bracos.fracao_primario",
    "fracao_silencio": "bracos.fracao_silencio",
    "fracao_prng": "bracos.fracao_prng",
    "fracao_pedido": "bracos.fracao_pedido",
    "fracao_marcados_pedido": "bracos.fracao_marcados_pedido",
    "dias_coleta": "calendario.dias_coleta",
    "fracao_injetada": "tamanho.fracao_injetada",
    "eps_injecao": "injecao.eps_injecao",
    "c_final": "regra_decisao.c_final",
    "alfa": "regra_decisao.alfa",
    "eps_fracasso": "regra_decisao.eps_fracasso",
    "eps_pear": "referencias_eps.eps_pear",
    "eps_portreg": "referencias_eps.eps_portreg",
    "n_exp_nulos_exame": "exame_de_admissao.n_exp_nulos_exame",
    "fracao_teto_desvios": "tetos_perdas.fracao_teto_desvios",
    "fracao_teto_perdas": "tetos_perdas.fracao_teto_perdas",
    "teto_lacre_sem_sorteio": "tetos_perdas.teto_lacre_sem_sorteio",
    "limiar_T_preditivo": "portao_validade.limiar_T_preditivo",
}
PARAM_SO_SCRIPT = {"dias_escala_reduzida", "kappa_hat"}  # escala de teste; kappa fictício do caso S3


# ---------------------------------------------------------------- utilidades numéricas
def sf(z):
    """P(N(0,1) >= z)."""
    return 0.5 * math.erfc(z / math.sqrt(2))


def inv_sf(p):
    lo, hi = -40.0, 40.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if sf(mid) > p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def lpmf(i, n, p):
    return (math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
            + i * math.log(p) + (n - i) * math.log1p(-p))


def pmf(i, n, p):
    return math.exp(lpmf(i, n, p))


def limite_inferior(n, p, cauda=0.005):
    acum, lo = 0.0, 0
    while lo <= n and acum + pmf(lo, n, p) <= cauda:
        acum += pmf(lo, n, p)
        lo += 1
    return lo


def teto(n, p, cauda=0.005):
    acum, hi = 0.0, n
    while hi >= 0 and acum + pmf(hi, n, p) <= cauda:
        acum += pmf(hi, n, p)
        hi -= 1
    return hi


def cauda_sup(k, n, p):
    """P(X >= k)."""
    return sum(pmf(i, n, p) for i in range(k, n + 1))


def critbinom(n, p, q):
    """Menor k com P(X <= k) >= q (pela cauda superior, para q perto de 1)."""
    alfa, cauda = 1.0 - q, 0.0
    for k in range(n, -1, -1):
        t = pmf(k, n, p)
        if cauda + t > alfa:
            return k
        cauda += t
    return 0


def eh_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def eh_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def eh_hex(x, n):
    return isinstance(x, str) and len(x) == n and all(c in "0123456789abcdef" for c in x)


def impressao(v):
    s = json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]


def hash_cadeia_drand(periodo_s, genese_unix, chave_hex, group_hash_hex, beacon_id):
    """Hash da cadeia drand: SHA-256(uint32 BE período || int64 BE gênese || chave || group_hash || beacon_id)."""
    h = hashlib.sha256()
    h.update(struct.pack(">I", periodo_s))
    h.update(struct.pack(">q", genese_unix))
    h.update(bytes.fromhex(chave_hex))
    h.update(bytes.fromhex(group_hash_hex))
    h.update(beacon_id.encode("utf-8"))
    return h.hexdigest()


def blocos(P):
    for nome, bloco in P.items():
        if not nome.startswith("_") and isinstance(bloco, dict):
            yield nome, bloco


def status_efetivo(P):
    """{(bloco, campo): status} para todo campo não '_' de todo bloco."""
    out = {}
    for nome, bloco in blocos(P):
        st = bloco.get("_status")
        pc = bloco.get("_status_por_campo", {})
        for campo in bloco:
            if not campo.startswith("_"):
                out[(nome, campo)] = pc.get(campo, st)
    return out


def travas_atuais(P):
    trav = {f"{b}.{c}": impressao(P[b][c]) for (b, c), st in status_efetivo(P).items() if st == "decidido"}
    stat, chaves = {}, {}
    for nome, bloco in blocos(P):
        stat[nome] = bloco.get("_status")
        for campo, stc in bloco.get("_status_por_campo", {}).items():
            stat[f"{nome}.{campo}"] = stc
        chaves[nome] = sorted(c for c in bloco if not c.startswith("_"))
    return trav, stat, chaves


def levinson_r2(rho):
    """R^2 do melhor preditor linear com len(rho) lags (Levinson-Durbin); 1.0 se não for positiva definida."""
    phi, v = [], 1.0
    for k in range(1, len(rho) + 1):
        a = (rho[k - 1] - sum(phi[j] * rho[k - 2 - j] for j in range(k - 1))) / v
        phi = [phi[j] - a * phi[k - 2 - j] for j in range(k - 1)] + [a]
        v *= (1 - a * a)
        if v <= 0:
            return 1.0
    return 1 - v


def ler_param_script():
    """Lê o dicionário PARAM do script de poder pelo ast, sem executar o script."""
    arv = ast.parse(SCRIPT_PODER.read_text(encoding="utf-8"))

    def avaliar(no):
        if isinstance(no, ast.Constant):
            return no.value
        if isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.USub):
            return -avaliar(no.operand)
        if isinstance(no, ast.BinOp):
            a, b = avaliar(no.left), avaliar(no.right)
            if isinstance(no.op, ast.Pow):
                return a ** b
            if isinstance(no.op, ast.Mult):
                return a * b
        raise ValueError(f"expressão não suportada no PARAM: {ast.dump(no)}")

    for no in arv.body:
        if isinstance(no, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "PARAM" for t in no.targets):
            return {avaliar(k): avaliar(v) for k, v in zip(no.value.keys, no.value.values)}
    raise ValueError("PARAM não encontrado no script de poder")


# ---------------------------------------------------------------- validação
def validar(P, S, PARAM, pre_selo=False, checar_travas=True):
    """Devolve (erros, pendências, relatório). Não imprime nada."""
    erros = []

    def ok(cond, msg):
        if not cond:
            erros.append(msg)
        return cond

    pendencias, rel = [], {}
    try:
        _validar(P, S, PARAM, pre_selo, checar_travas, ok, erros, pendencias, rel)
    except (KeyError, TypeError, ValueError, AttributeError, IndexError) as e:
        erros.append(f"estrutura inválida ({type(e).__name__}: {e})")
    return erros, pendencias, rel


def _validar(P, S, PARAM, pre_selo, checar_travas, ok, erros, pendencias, rel):
    ok(isinstance(P.get("versao"), str) and re.fullmatch(r"\d+\.\d+\.\d+", P.get("versao", "")), "versao ausente ou fora do formato X.Y.Z")
    ok("selado com /selar" in P.get("_sobre", {}).get("nota", ""), "_sobre.nota não diz que o arquivo é selado com /selar antes da coleta")

    # ------------------------------------------------ 1. estrutura e status
    for nome, bloco in blocos(P):
        if not ok("_fonte" in bloco and isinstance(bloco["_fonte"], str) and bloco["_fonte"], f"{nome}: falta _fonte"):
            continue
        st = bloco.get("_status")
        if not ok(st in STATUS, f"{nome}: _status inválido ({st})"):
            continue
        por_campo = bloco.get("_status_por_campo", {})
        for campo, stc in por_campo.items():
            ok(campo in bloco, f"{nome}._status_por_campo cita campo inexistente: {campo}")
            ok(stc in STATUS, f"{nome}.{campo}: status inválido ({stc})")
        for campo, stc in por_campo.items():
            if stc != "decidido":
                pendencias.append((stc, f"{nome}.{campo}"))
        demais = [c for c in bloco if not c.startswith("_") and c not in por_campo]
        if st != "decidido" and demais:
            pendencias.append((st, f"{nome} ({', '.join(demais)})" if por_campo else nome))
        for campo, v in bloco.items():
            if campo.startswith("_") or v is not None:
                continue
            ok(por_campo.get(campo, st) != "decidido", f"{nome}.{campo} é null mas está como decidido")
    efetivo = status_efetivo(P)
    for (bl, campo), st in efetivo.items():
        if st == "definido_no_selo":
            ok(f"{bl}.{campo}" in SO_NO_DIA, f"{bl}.{campo} está como definido_no_selo, mas só os campos de SO_NO_DIA "
                                              f"podem esperar o dia; regras de cálculo têm de ser decidido ou proposto")
    for k in sorted(SO_NO_DIA):
        bl, campo = k.split(".")
        ok(efetivo.get((bl, campo)) == "definido_no_selo", f"{k} (SO_NO_DIA) sumiu ou não está como definido_no_selo")

    # ------------------------------------------------ 2. travas
    if checar_travas:
        trav, stat, chaves = travas_atuais(P)
        for bl in sorted(set(chaves) | set(CHAVES_REF)):
            if bl not in CHAVES_REF:
                erros.append(f"chaves: bloco novo {bl} (exige atualizar o validador)")
            elif bl not in chaves:
                erros.append(f"chaves: o bloco {bl} sumiu do arquivo")
            elif chaves[bl] != CHAVES_REF[bl]:
                novos = sorted(set(chaves[bl]) - set(CHAVES_REF[bl]))
                tirados = sorted(set(CHAVES_REF[bl]) - set(chaves[bl]))
                erros.append(f"chaves: {bl} com campo novo {novos} ou tirado {tirados} (exige atualizar o validador)")
        for k, h in trav.items():
            if k not in TRAVAS:
                erros.append(f"trava: {k} está como decidido e não tem trava no validador (campo novo ou promovido)")
            elif TRAVAS[k] != h:
                erros.append(f"trava: o texto ou valor de {k} mudou (decidido; esperado {TRAVAS[k]}, obtido {h})")
        for k in TRAVAS:
            if k not in trav:
                erros.append(f"trava: {k} sumiu ou deixou de estar como decidido")
        for k, s in stat.items():
            if STATUS_REF.get(k) != s:
                erros.append(f"status: {k} = {s}, referência = {STATUS_REF.get(k)} (mudança de status exige atualizar o validador)")
        for k in STATUS_REF:
            if k not in stat:
                erros.append(f"status: {k} sumiu do arquivo")

    # ------------------------------------------------ 3. regras escritas (mensagens próprias)
    z = P["zonas"]
    ok(z["ordem"] == ["Invalido", "Sucesso", "Fracasso", "Inconclusivo"], "ordem das zonas")
    ok(z["Sucesso"] == "portão aprovado e Z_dec >= c_final", "zonas.Sucesso diferente do PM §3.9 (só Z_dec do primário decide)")
    ok("eps_sup < eps_fracasso" in z["Fracasso"] and "eps_hat" not in z["Fracasso"], "zonas.Fracasso tem de usar eps_sup (PM §3.9)")
    ok(z["frase_obrigatoria"] == "um positivo não identifica o agente", "frase obrigatória")
    pv = P["portao_validade"]
    itens = pv["itens"]
    ok(isinstance(itens, list) and len(itens) >= 10, "portao_validade.itens incompleto")
    for chave, desc in (("|T| < limiar_T_preditivo", "T preditivo"), ("compromisso", "compromisso"),
                        ("injetor só nos marcados", "injetor"), ("cobertura de carimbo", "cobertura"),
                        ("rodada de liberação certa", "rodada de liberação"), ("perdas dentro dos tetos", "tetos"),
                        ("alvos conferidos", "alvos"), ("injeções recuperadas", "injeções"),
                        ("todo ciclo selado tem o seu bloco", "blocos"), ("exame de admissão", "exame")):
        ok(any(chave in it for it in itens), f"portao_validade.itens sem o item '{desc}'")
    ok(pv["calculado_antes_do_Z"] is True, "o portão é calculado antes do Z")
    r = P["regra_decisao"]
    ok("não injetados" in r["estatistica"] and "Z_dec = S / sqrt(V_dec)" in r["estatistica"], "regra_decisao.estatistica (S sem os injetados; Z_dec = S / sqrt(V_dec))")
    ok(r["V_dec"] == "max(V_bin, V_SIL, V_rand, V_TS)", "V_dec diferente do PM §3.6")
    ok("k = 1 .. M-1" in r["V_TS"] and r["time_slides"] == "todos os deslocamentos circulares", "V_TS: todos os deslocamentos circulares (PM §3.6)")
    ok(r["p_empirico_decide"] is False, "o p empírico não decide (PM §3.6)")
    ok(r["p_reportado"] == "1 - Phi(Z_dec)", "p reportado = 1 - Phi(Z_dec) (PM §3.6)")
    al = P["alvo"]
    ok("XOR polaridade" in al["PERGUNTA"] and "randomness de R*" in al["PERGUNTA"], "alvo de PERGUNTA = LSB(randomness de R*) XOR polaridade")
    inj = P["injecao"]
    ok(inj["bracos"] == ["PEDIDO"], "injeção só em PEDIDO (PM §3.8, §7.1 item 5)")
    ok("no bit bruto" in inj["onde"] and "antes do hash" in inj["onde"], "injecao.onde (bit bruto, antes do hash, da cifragem e do selo)")
    ok(r["V_SIL"] == "M * média de d^2 nos ciclos SILENCIO", "V_SIL = M * média de d^2 nos ciclos SILENCIO (PM §3.6)")
    ok(r["V_rand"] == "soma de d_i^2 nos ciclos primários", "V_rand = soma de d_i^2 nos ciclos primários (PM §3.6)")
    ok(r["V_bin"] == "M * n / 4", "V_bin = M * n / 4 (PM §3.6)")
    ok("sem nenhuma exclusão pelo valor de d" in r["conjunto_V_SIL"] and "todos os ciclos SILENCIO válidos" in r["conjunto_V_SIL"],
       "conjunto_V_SIL: todos os SILENCIO válidos, sem exclusão pelo valor de d (um subconjunto sem os d^2 altos baixaria a V_SIL e inflaria o Z_dec)")
    ok("ordem crescente do número do ciclo do calendário" in r["ordem_V_TS"], "ordem_V_TS: ordem crescente do número do ciclo do calendário (outra ordem apaga o que a V_TS pega)")
    ok("não injetados" in r["conjunto_S_V_rand_V_TS"] and "os mesmos M ciclos para S, V_rand e V_TS" in r["conjunto_S_V_rand_V_TS"],
       "conjunto_S_V_rand_V_TS: os mesmos M ciclos, não injetados (o sinal injetado não entra no primário)")
    ok(r["estimativa"] == "eps_hat = S / (M * n); EP = sqrt(V_dec) / (M * n)", "regra_decisao.estimativa (eps_hat e EP com a V_dec; PM §3.6)")
    ok(r["eps_sup"].startswith("eps_hat + z_eps_sup * EP"), "regra_decisao.eps_sup = eps_hat + z_eps_sup * EP (PM §3.9)")
    ok("PEDIDO não marcados e PERGUNTA" in pv["estatistica_T"]
       and "PRNG fora" in pv["estatistica_T"] and "d_prev" in pv["estatistica_T"],
       "portao_validade.estatistica_T: soma sobre PEDIDO não marcados e PERGUNTA, d_prev só da fonte física (PM §3.9)")
    ok("compromisso" in pv["resultado_se_falhar"] and "Inválido (desvio) para os tetos" in pv["resultado_se_falhar"]
       and "Inválido (artefato)" in pv["resultado_se_falhar"], "portao_validade.resultado_se_falhar sem algum item (PM §3.9)")
    vdi = pv["V_dec_injetados"]
    ok(all(x in vdi for x in ("M_inj * n / 4", "conjunto_V_SIL", "ordem crescente do número do ciclo do calendário",
                              "o maior dos quatro", "z_ic_injecao")),
       "portao_validade.V_dec_injetados: os quatro termos sobre os injetados, V_SIL do mesmo conjunto, V_TS em ordem de k")
    ok("trancada no registro" in al["PEDIDO"], "alvo.PEDIDO: direção sorteada pelo daemon e trancada no registro")
    ok("int(randomness_hex, 16) & 1" in al["convencao_lsb"] and "assinatura BLS verificada" in al["convencao_lsb"],
       "alvo.convencao_lsb: LSB = int(randomness_hex, 16) & 1, com a assinatura verificada")
    ok("selo não seja anterior a horario(R*)" in P["rodada_alvo"]["rejeicao_automatica"], "rodada_alvo.rejeicao_automatica (selo anterior a horario(R*))")
    rf = P["rodada_alvo"]["regra_frescor_R0"]
    ok("max_idade_R0_s" in rf and "desvio" in rf and "não lacra nem sorteia" in rf, "rodada_alvo.regra_frescor_R0: R0 velho não lacra nem sorteia e conta como desvio")
    ft = P["falha_tlock_prazo"]["regra_fim_ciclo"]
    ok("MESMO registro" in ft and "desvio" in ft and "sem selo" in ft, "falha_tlock_prazo.regra_fim_ciclo: mesmo registro, sem selo, conta como desvio")
    br = P["health_tests"]["bloco_reprovado"]
    ok("antes da abertura" in br and "lacuna" in br and "não muda depois" in br, "health_tests.bloco_reprovado: marcado antes da abertura, lacuna, não muda")
    ok("fim_coleta_unix + ots.f_ots_s" in P["trava_de_tempo"]["regra_rodada_liberacao"], "trava_de_tempo.regra_rodada_liberacao: fim da coleta + F_ots (PM §7.1 item 1)")
    ok(P["abertura"]["aberturas_permitidas"] == 1, "uma única abertura (PM §7.1 item 8)")
    ok(P["abertura"]["quem_dispara"].startswith("só o dono"), "abertura.quem_dispara: só o dono (PM §7.1 item 8)")
    ok(NUNCA_MOSTRA_MIN <= set(P["status_cego"]["nunca_mostra"]), f"status_cego.nunca_mostra sem algum de {sorted(NUNCA_MOSTRA_MIN)}")
    ok(P["fonte_de_bits"]["sem_som_de_saida"] is True, "sem som de saída na fase do microfone (PM §3.4)")
    pe = P["persistencia"]
    ok(pe["fsync_arquivo_bloco"] is True and pe["fsync_diretorio_bloco"] is True, "fsync do arquivo e do diretório do bloco (PM §7.1 item 3a)")
    ok(FSYNC_LOG_MIN <= set(pe["fsync_log_apos_cada_registro"]), "fsync do log depois de lacre, sorteio e selo (PM §7.1 item 3c)")

    # ------------------------------------------------ 4. consistência interna
    c = P["ciclo"]
    ok(eh_int(c["duracao_s"]) and c["duracao_s"] > 0, "ciclo.duracao_s")
    ok(c["ciclos_por_dia"] == 86400 // c["duracao_s"], "ciclo.ciclos_por_dia != 86400 / duracao_s")
    n = c["n_bits_por_ciclo"]
    ok(eh_int(n) and n > 0, "ciclo.n_bits_por_ciclo")
    geracao_s = n / c["taxa_amostragem_hz"]
    ok(geracao_s < c["duracao_s"], "a geração não cabe no ciclo")
    ok(c["mascara_xor"]["fase_primeiro_bit"] == 1 and c["mascara_xor"]["gravada"] is False, "máscara XOR: m_0 = 1 e saída XOR não gravada (PM §3.2 passo 4)")

    b = P["bracos"]
    fr = b["fracoes"]
    ok(set(fr) == {"PEDIDO", "PERGUNTA", "SILENCIO", "PRNG"}, "bracos.fracoes: braços errados")
    ok(all(eh_num(v) and 0 < v < 1 for v in fr.values()), "bracos.fracoes fora de (0, 1)")
    ok(abs(sum(fr.values()) - 1) < 1e-12, "bracos.fracoes não somam 1")
    ok(abs(b["fracao_primario"] - (fr["PEDIDO"] + fr["PERGUNTA"])) < 1e-12, "fracao_primario != PEDIDO + PERGUNTA")
    ok(b["fracao_silencio"] == fr["SILENCIO"] and b["fracao_prng"] == fr["PRNG"] and b["fracao_pedido"] == fr["PEDIDO"], "frações repetidas divergem de bracos.fracoes")
    ok(b["bracos_primarios"] == ["PEDIDO", "PERGUNTA"], "bracos_primarios")
    ok(b["fracao_marcados_pedido"] == inj["fracao_marcados_pedido"], "fracao_marcados_pedido diverge entre bracos e injecao")
    bd = P["bracos_detalhe"]
    ok(0 < bd["prng_fracao_subtipo_pedido"] < 1 and bd["prng_semente_bytes"] >= 32, "bracos_detalhe")

    cal = P["calendario"]
    ok(cal["ciclos_calendario"] == cal["dias_coleta"] * c["ciclos_por_dia"], "calendario.ciclos_calendario != dias * ciclos_por_dia")
    ok(cal["sem_olhada_intermediaria"] is True, "a F1 não tem olhada (T-150)")

    t = P["tamanho"]
    m_dia = round(c["ciclos_por_dia"] * b["fracao_primario"])
    m_plan = m_dia * cal["dias_coleta"]
    frac_inj = inj["fracao_marcados_pedido"] * b["fracao_pedido"] / b["fracao_primario"]
    m_inj = round(m_plan * t["fracao_injetada"])
    ok(t["ciclos_primarios_por_dia"] == m_dia, "tamanho.ciclos_primarios_por_dia")
    ok(t["ciclos_primarios_planejados"] == m_plan, "tamanho.ciclos_primarios_planejados")
    ok(abs(t["fracao_injetada"] - frac_inj) < 1e-12, f"tamanho.fracao_injetada != 4% dos PEDIDO / primários ({frac_inj})")
    ok(t["ciclos_injetados_esperados"] == m_inj, "tamanho.ciclos_injetados_esperados")
    ok(t["ciclos_primarios_sem_injecao"] == m_plan - m_inj, "tamanho.ciclos_primarios_sem_injecao")
    ok(t["n_bits_planejado"] == m_plan * n, "tamanho.n_bits_planejado")
    ok(t["n_bits_primario_sem_injecao"] == (m_plan - m_inj) * n, "tamanho.n_bits_primario_sem_injecao")
    ok(t["ciclos_silencio_planejados"] == round(c["ciclos_por_dia"] * b["fracao_silencio"]) * cal["dias_coleta"], "tamanho.ciclos_silencio_planejados")

    alfa, cf = r["alfa"], r["c_final"]
    ok(0 < alfa < 0.5 and r["teste"] == "unilateral" and r["olhadas"] == 0, "regra_decisao: alfa, teste ou olhadas")
    ok(sf(cf) <= alfa, f"P(Z >= c_final) = {sf(cf):.6f} > alfa")
    ok(sf(round(cf - 0.001, 3)) > alfa, "c_final não é o menor valor de 3 casas com P(Z >= c) <= alfa")
    z95 = inv_sf(0.05)
    ok(abs(r["z_eps_sup"] - z95) < 5e-4 and r["z_eps_sup"] >= z95, f"z_eps_sup ({r['z_eps_sup']}) != z_0,95 ({z95:.4f})")
    ok(0 < r["eps_fracasso"] < P["referencias_eps"]["eps_pear"], "eps_fracasso")

    # injeção e calibração
    ok(inj["k_inj_base"] == round(inj["eps_injecao"] * n), "k_inj_base != eps_injecao * n")
    ok(abs(inj["z_ic_injecao"] - inv_sf((1 - inj["portao_ic_bilateral"]) / 2)) < 1e-4, "z_ic_injecao != z_0,995")
    cal_b = P["calibracao"]
    kmin, kmax, rmax = cal_b["kappa_min"], cal_b["kappa_max"], cal_b["rho_lag1_ic_sup_max"]
    ok(eh_num(kmin) and eh_num(kmax) and 0 < kmin < 1 < kmax <= KAPPA_MAX_PM, f"calibracao: kappa_min < 1 < kappa_max <= {KAPPA_MAX_PM} (PM §3.9)")
    ok(eh_num(rmax) and 0 < rmax <= RHO_MAX_PM, f"calibracao.rho_lag1_ic_sup_max fora de (0, {RHO_MAX_PM}] (PM §3.6, §7.1)")
    r2max, rmax_l = cal_b["r2_previsao_lags_1_10_max"], cal_b["rho_lags_2_10_ic_sup_max"]
    ok(eh_num(rmax_l) and 0 < rmax_l <= RHO_MAX_PM, f"calibracao.rho_lags_2_10_ic_sup_max fora de (0, {RHO_MAX_PM}]")
    ok(eh_num(r2max) and 0 < r2max <= RHO_MAX_PM ** 2 + 1e-12, f"calibracao.r2_previsao_lags_1_10_max acima de {RHO_MAX_PM}^2 (força de previsão do AR(1) com rho = {RHO_MAX_PM})")
    ok(eh_num(cal_b["alfa_compat_ar1"]) and 0 < cal_b["alfa_compat_ar1"] <= 0.05, "calibracao.alfa_compat_ar1 fora de (0, 0,05]")
    ok("Ljung-Box" in cal_b["teste_compat_ar1"] and "lags 1 a 10" in cal_b["teste_compat_ar1"], "calibracao.teste_compat_ar1: Ljung-Box, lags 1 a 10")
    ok("intervalo de confiança bilateral de 95%" in cal_b["regra_rho_lag1_ic_sup"] and "lag 1" in cal_b["regra_rho_lag1_ic_sup"]
       and "limite superior" in cal_b["regra_rho_lag1_ic_sup"],
       "calibracao.regra_rho_lag1_ic_sup: limite superior do IC bilateral de 95% do lag 1 (um IC mais estreito deixa passar deriva)")
    ok("Levinson-Durbin" in cal_b["regra_r2_previsao"] and "lags 1 a 10" in cal_b["regra_r2_previsao"], "calibracao.regra_r2_previsao: Levinson-Durbin, lags 1 a 10")
    crit = cal_b["criterio_reprovacao"]
    ok(all(x in crit for x in ("kappa_max", "kappa_min", "rho_lag1_ic_sup_max", "rho_lags_2_10_ic_sup_max", "r2_previsao_lags_1_10_max", "h_min_por_bit_min")),
       "calibracao.criterio_reprovacao sem algum dos critérios de aceite")
    ac = cal_b["autocorrelacao_d_entre_ciclos"]
    if ac is not None:
        bom = isinstance(ac, dict) and eh_int(ac.get("K")) and isinstance(ac.get("rho"), list) and isinstance(ac.get("ic_sup"), list) \
            and len(ac["rho"]) == 10 and len(ac["ic_sup"]) == 10 and all(eh_num(x) for x in ac["rho"] + ac["ic_sup"])
        if ok(bom, "calibracao.autocorrelacao_d_entre_ciclos fora do formato (K, rho e ic_sup com 10 lags)"):
            ok(all(i >= rr for i, rr in zip(ac["ic_sup"], ac["rho"])), "autocorrelacao: ic_sup abaixo da estimativa")
            ok(cal_b["rho_lag1_ic_sup"] == ac["ic_sup"][0], "rho_lag1_ic_sup != autocorrelacao_d_entre_ciclos.ic_sup[0]")
            ok(max(ac["ic_sup"][1:]) <= rmax_l, f"autocorrelacao: IC sup de algum lag de 2 a 10 > {rmax_l}: o microfone reprova")
            r2v = levinson_r2(ac["rho"])
            ok(r2v <= r2max, f"autocorrelacao: R^2 de previsão dos lags 1 a 10 = {r2v:.4f} > {r2max}: o microfone reprova")
    elif cal_b["rho_lag1_ic_sup"] is not None:
        erros.append("rho_lag1_ic_sup preenchido sem autocorrelacao_d_entre_ciclos")
    kh = cal_b["kappa_hat"]
    iv = P["injecao_valores"]
    if kh is not None:
        ok(eh_num(kh) and kmin <= kh <= kmax, f"calibracao.kappa_hat = {kh} fora da faixa de aceite [{kmin}, {kmax}]: o microfone reprova (PM §3.10)")
        if eh_num(kh) and kh > 0:
            k_esp = round(200 * math.sqrt(max(1.0, kh)))
            ok(iv["k_inj"] == k_esp, f"injecao_valores.k_inj != round(200 sqrt(max(1, {kh}))) = {k_esp}")
            ok(iv["eps_inj"] is not None and abs(iv["eps_inj"] - inj["eps_injecao"] * math.sqrt(max(1.0, kh))) < 1e-12, "injecao_valores.eps_inj fora da fórmula")
    else:
        ok(iv["k_inj"] is None and iv["eps_inj"] is None, "k_inj ou eps_inj preenchidos sem kappa_hat")
    rho = cal_b["rho_lag1_ic_sup"]
    if rho is not None:
        ok(eh_num(rho) and rho <= rmax, f"calibracao.rho_lag1_ic_sup = {rho} > {rmax}: o microfone reprova (PM §3.6, §3.10)")
    kappas = [0.8, 1.0, 1.3, 2.0, 4.0, kmax] + ([kh] if eh_num(kh) and kh > 0 else [])
    for kk in kappas:  # o injetado fica abaixo de meio desvio padrão de d (PM §7.1 item 5)
        ok(round(200 * math.sqrt(max(1.0, kk))) < 0.5 * math.sqrt(max(1.0, kk) * n / 4), f"k_inj >= meio desvio padrão de d com kappa {kk}")

    # tetos
    tp = P["tetos_perdas"]
    for campo in ("teto_desvios", "teto_perdas", "teto_lacre_sem_sorteio"):
        ok(eh_int(tp[campo]) and tp[campo] >= 0, f"tetos_perdas.{campo} tem de ser inteiro >= 0")
    ok(tp["teto_desvios"] == math.floor(tp["fracao_teto_desvios"] * cal["ciclos_calendario"]), "teto_desvios != floor(fração * ciclos_calendario)")
    ok(tp["teto_perdas"] == math.floor(tp["fracao_teto_perdas"] * cal["ciclos_calendario"]), "teto_perdas != floor(fração * ciclos_calendario)")
    ok(tp["teto_desvios"] <= tp["teto_perdas"], "teto_desvios > teto_perdas")
    ok(pv["limiar_T_preditivo"] > 0, "limiar_T_preditivo")

    # trava de tempo (nomes lidos pela /abrir-lacre) e hash da cadeia
    tr = P["trava_de_tempo"]
    ok(all(k in tr for k in CAMPOS_TRAVA), f"trava_de_tempo sem algum de {CAMPOS_TRAVA}")
    ok(tr["cadeia"] == CADEIA_PM, "trava_de_tempo.cadeia diferente da cadeia inteira fixada no PM §7.1 item 1")
    ok(eh_hex(tr["chave_publica"], 192), "chave_publica não é hex de 96 bytes (G2 do esquema bls-unchained-g1)")
    ok(eh_hex(tr["group_hash"], 64), "group_hash")
    ok(tr["esquema"] == "bls-unchained-g1-rfc9380" and tr["periodo_s"] == 3, "esquema ou período diferente do PM §7.1 item 1")
    ok(eh_int(tr["genese_unix"]) and 1.6e9 < tr["genese_unix"] < 1.8e9, "genese_unix")
    if eh_hex(tr["chave_publica"], 192) and eh_hex(tr["group_hash"], 64) and eh_int(tr["genese_unix"]) and eh_int(tr["periodo_s"]):
        hc = hash_cadeia_drand(tr["periodo_s"], tr["genese_unix"], tr["chave_publica"], tr["group_hash"], tr["beacon_id"])
        rel["hash_cadeia"] = hc
        ok(hc == tr["cadeia"], "hash recomputado (período, gênese, chave pública, group_hash, beacon_id) != cadeia: algum desses valores está errado")
    ok(tr["rodadas_de_liberacao_permitidas"] == 1, "a F1 tem uma única rodada de liberação (sem olhada)")
    ots = P["ots"]
    ok(eh_int(ots["f_ots_s"]) and eh_int(ots["folga_horario_blocos_s"]), "folgas do OTS têm de ser inteiras")
    ok(ots["f_ots_s"] > ots["folga_horario_blocos_s"], "f_ots_s <= folga_horario_blocos_s: a cobertura de carimbo reprovaria por construção")
    ok(ots["folga_horario_blocos_s"] >= DEFASAGEM_MTP_MAX_S,
       f"ots.folga_horario_blocos_s < {DEFASAGEM_MTP_MAX_S} (defasagem máxima da MTP aceita): um bloco minerado depois de R_fim com horário atrasado cobriria um log reescrito")
    lat = ots["latencia_ots_max_s"]
    if lat is not None:
        ok(eh_num(lat) and lat > 0 and ots["f_ots_s"] >= lat + ots["folga_horario_blocos_s"],
           "ots.f_ots_s < latencia_ots_max_s + folga_horario_blocos_s: a cobertura reprovaria uma F1 honesta")

    def horario(rr):
        return tr["genese_unix"] + (rr - 1) * tr["periodo_s"]

    cd = P["calendario_datas"]
    ok(eh_num(cd["tolerancia_lacre_s"]) and 0 < cd["tolerancia_lacre_s"] < c["duracao_s"], "calendario_datas.tolerancia_lacre_s fora de (0, duracao_s)")
    if cd["inicio_coleta_unix"] is not None:
        ok(cd["fim_coleta_unix"] == cd["inicio_coleta_unix"] + cal["dias_coleta"] * 86400, "fim_coleta_unix != inicio + dias * 86400")
    if cd["fim_coleta_unix"] is not None:
        alvo_t = cd["fim_coleta_unix"] + ots["f_ots_s"]
        r_fim = math.ceil((alvo_t - tr["genese_unix"]) / tr["periodo_s"]) + 1
        ok(tr["rodada_liberacao"] == r_fim, f"rodada_liberacao != {r_fim} (primeira rodada com horário >= fim + F_ots)")
        ok(horario(r_fim) >= alvo_t > horario(r_fim - 1), "regra da rodada de liberação mal calculada")
    elif tr["rodada_liberacao"] is not None:
        erros.append("rodada_liberacao preenchida sem fim_coleta_unix")
    ex_fim = 1797811200  # instante de exemplo, só para conferir a fórmula (não é parâmetro)
    ex_r = math.ceil((ex_fim + ots["f_ots_s"] - tr["genese_unix"]) / tr["periodo_s"]) + 1
    ok(horario(ex_r) >= ex_fim + ots["f_ots_s"] > horario(ex_r - 1), "fórmula de R_fim falha no exemplo")

    # orçamento do ciclo: frescor de R0 e prazos do tlock
    ra = P["rodada_alvo"]
    fp = P["falha_tlock_prazo"]
    ok(ra["deslocamento_R_estrela"] == DESLOCAMENTO_PM, f"deslocamento_R_estrela != {DESLOCAMENTO_PM} (PM §3.2 passo 1; muda só com decisão da T-149)")
    idade = ra["max_idade_R0_s"]
    ok(eh_num(idade) and tr["periodo_s"] <= idade, "max_idade_R0_s tem de ser >= periodo_s (a última rodada pode ter até um período)")
    janela_min = ra["deslocamento_R_estrela"] * tr["periodo_s"] - idade
    margem = janela_min - fp["prazo_retry_tlock_s"] - geracao_s
    ok(margem >= fp["margem_minima_selo_s"], f"prazo do tlock do sorteio deixa só {margem:.1f} s para selar")
    ok(fp["prazo_retry_tlock_s"] + geracao_s <= fp["prazo_cifragem_fim_ciclo_s"], "o prazo do registro de fim de ciclo termina antes do fim da geração")
    ok(fp["prazo_cifragem_fim_ciclo_s"] + fp["margem_minima_selo_s"] <= janela_min, "prazo do registro de fim de ciclo + margem passa da janela mínima até R*")
    ok(ra["deslocamento_R_estrela"] * tr["periodo_s"] <= c["duracao_s"], "R* cai depois do fim do ciclo")
    rel.update(janela_min=janela_min, geracao_s=geracao_s, margem=margem, prazo=fp["prazo_retry_tlock_s"],
               prazo_fim=fp["prazo_cifragem_fim_ciclo_s"], idade=idade)

    # health tests
    ht = P["health_tests"]
    a_ht = 2.0 ** ht["alfa_falso_alarme_log2"]
    ok(-40 <= ht["alfa_falso_alarme_log2"] <= -20, "alfa dos health tests fora de 2^-40 .. 2^-20")
    C_rct_ideal = 1 + math.ceil(-ht["alfa_falso_alarme_log2"] / 1.0)
    alarmes_rct = cal["ciclos_calendario"] * n * 2.0 ** -(C_rct_ideal - 1)
    alarmes_rct_20 = cal["ciclos_calendario"] * n * 2.0 ** -20
    C_apt_ideal = 1 + critbinom(ht["janela_apt"], 0.5, 1 - a_ht)
    alarmes_apt = cal["ciclos_calendario"] * (n // ht["janela_apt"]) * cauda_sup(C_apt_ideal, ht["janela_apt"], 0.5)
    ok(alarmes_rct + alarmes_apt < 1, "health tests: falso alarme esperado >= 1 bloco por coleta numa fonte ideal")
    h = cal_b["h_min_por_bit"]
    if h is not None:
        ok(0 < h <= 1, "h_min_por_bit fora de (0, 1]")
        if cal_b["h_min_por_bit_min"] is not None:
            ok(h >= cal_b["h_min_por_bit_min"], "h_min_por_bit abaixo do mínimo de aceite: o microfone reprova")

    # exame de admissão
    ex = P["exame_de_admissao"]
    lo, hi = limite_inferior(ex["n_exp_nulos_exame"], alfa), teto(ex["n_exp_nulos_exame"], alfa)
    ok(ex["intervalo_nulo"] == [lo, hi], f"intervalo_nulo != [{lo}, {hi}] (binomial exata de 99%)")
    ok(ex["teto_estresse"] == hi, "teto_estresse != teto do intervalo")
    p_cob = sum(pmf(i, ex["n_cobertura"], 0.05) for i in range(ex["max_fracasso_cobertura"] + 1, ex["n_cobertura"] + 1))
    ok(p_cob < 0.01, f"cobertura: P(reprovar pipeline correto) = {p_cob:.4f}")
    ok(abs(ex["eps_cobertura"] - r["eps_fracasso"]) < 1e-15, "eps_cobertura != eps_fracasso")
    se_f = 1 / (2 * math.sqrt(t["ciclos_primarios_sem_injecao"] * n))
    poder = 1 - sf(ex["eps_poder_base"] / se_f - cf)
    p_passa = cauda_sup(ex["min_cruzam_poder"], ex["n_poder"], poder)
    ok(poder >= 0.99 and p_passa > 0.999, f"poder do exame: {poder:.4f}, P(passar) = {p_passa:.4f}")
    ok(ex["cenarios_estresse"] == CENARIOS_ESTRESSE, "cenários diferentes de exame.py")
    ok(ex["cenario_calibrado"] == "calibrado_T060", "o cenário calibrado tem de ser o calibrado_T060, nem o A_ideal nem um de estresse (PM §3.8: ruído medido na T-060)")
    mr = ex["modelo_ruido_calibrado"]
    ok("kappa_hat" in mr and "rho_lag1_ic_sup" in mr and "AR(1)" in mr and "teste_compat_ar1" in mr,
       "exame_de_admissao.modelo_ruido_calibrado tem de usar kappa_hat e rho_lag1_ic_sup da calibração (PM §3.8)")
    ok(ex["cenario_referencia"].startswith("A_ideal"), "exame_de_admissao.cenario_referencia")
    ok(eh_int(ex["min_cruzam_poder"]) and MIN_CRUZAM_PM <= ex["min_cruzam_poder"] <= ex["n_poder"], f"exame: min_cruzam_poder < {MIN_CRUZAM_PM} (PM §3.8)")
    ta = P["teste_de_aceite"]
    ok(ta["selo_sem_bloco_permitidos"] == 0, "teste de aceite: zero selo sem bloco")
    p_sup = 1 - 0.05 ** (1 / ta["n_cortes_energia"])

    # ------------------------------------------------ 5. saída do script e PARAM
    def achar(padrao, nome):
        m = re.search(padrao, S)
        if not m:
            erros.append(f"saida.txt: não achei '{nome}'")
            return None
        return m.groups()

    def conf(padrao, nome, esperado, conv=float, tol=0.0):
        g = achar(padrao, nome)
        if g is None:
            return
        esp = esperado if isinstance(esperado, (list, tuple)) else [esperado]
        for v, e in zip([conv(x) for x in g], esp):
            if abs(v - e) > tol:
                erros.append(f"saida.txt: {nome} = {v}, arquivo = {e}")

    conf(r"ciclos primários por dia\s+= (\d+)", "ciclos primários por dia", t["ciclos_primarios_por_dia"], int)
    conf(r"ciclos primários planejados \(10 d\) = (\d+)", "ciclos primários planejados", m_plan, int)
    conf(r"ciclos injetados \(2%\)\s+= (\d+)", "ciclos injetados", t["ciclos_injetados_esperados"], int)
    conf(r"ciclos primários sem injeção, fim\s+= (\d+)\s+-> N = ([\d.e+]+) bits", "M e N do fim",
         [t["ciclos_primarios_sem_injecao"], t["n_bits_primario_sem_injecao"]], float, 1e6)
    conf(r"ciclos do calendário no plano = (\d+)", "ciclos do calendário", cal["ciclos_calendario"], int)
    conf(r"alfa pré-registrado = ([\d.]+)", "alfa", alfa)
    conf(r"fronteira final c = ([\d.]+)", "c_final", cf)
    conf(r"z_0,95 unilateral = ([\d.]+)", "z_0,95", r["z_eps_sup"], float, 5e-4)
    conf(r"(\d+) experimentos nulos; intervalo binomial de 99% em alfa = [\d.]+: (\d+) a (\d+) rejeições",
         "exame nulo", [ex["n_exp_nulos_exame"]] + ex["intervalo_nulo"], int)
    g = achar(r"usando eps = (\d+),(\d+)e-5", "eps do poder")
    if g is not None and abs(float(f"{g[0]}.{g[1]}") * 1e-5 - ex["eps_poder_base"]) > 1e-12:
        erros.append(f"saida.txt: eps do poder = {g[0]},{g[1]}e-5, arquivo = {ex['eps_poder_base']}")
    conf(r"aceitar <= (\d+):", "máximo em Fracasso na cobertura", ex["max_fracasso_cobertura"], int)
    conf(r"desvios <= (\d+) ciclos do calendário .*; perdas totais <= (\d+)", "tetos", [tp["teto_desvios"], tp["teto_perdas"]], int)
    conf(r"Teto proposto: <= (\d+) ciclos do calendário com lacre", "teto de lacre sem sorteio", tp["teto_lacre_sem_sorteio"], int)
    conf(r"Inválido se \|T\| >= (\d+(?:\.\d+)?)", "limiar do T", pv["limiar_T_preditivo"])
    conf(r"kappa_hat 1\.0: k_inj = (\d+)", "k_inj com kappa 1", inj["k_inj_base"], int)
    conf(r"kappa_hat 1\.3: k_inj = (\d+)", "k_inj com kappa 1,3", round(200 * math.sqrt(1.3)), int)
    conf(r"kappa_hat 4\.0: k_inj = (\d+)", "k_inj com kappa 4", round(200 * math.sqrt(4.0)), int)
    conf(r"N =\s+(\d+): p_sup = ([\d.]+); se a coleta tiver 5 cortes reais \(exemplo\), P\(algum selo sem bloco\) <= 0\.221",
         "cortes de energia", [ta["n_cortes_energia"], p_sup], float, 5e-4)
    conf(r"eps PEAR 1e-4\s+kappa 1: Z_esp =\s+([\d.]+)", "Z do PEAR",
         2 * P["referencias_eps"]["eps_pear"] * math.sqrt(t["n_bits_primario_sem_injecao"]), float, 0.01)
    conf(r"eps PortREG 1e-5\s+kappa 1: Z_esp =\s+([\d.]+)", "Z do PortREG",
         2 * P["referencias_eps"]["eps_portreg"] * math.sqrt(t["n_bits_primario_sem_injecao"]), float, 0.01)
    conf(r"kappa 1: EP\(eps\) = [\d.e+-]+; Fracasso <=> Z_dec < ([\d.]+)", "Fracasso em Z (kappa 1)",
         r["eps_fracasso"] / se_f - r["z_eps_sup"], float, 0.002)

    for chave, valor in PARAM.items():
        if chave in PARAM_SO_SCRIPT:
            continue
        if not ok(chave in MAPA_PARAM, f"PARAM do script tem a chave {chave}, sem lugar no arquivo (mapear em MAPA_PARAM ou PARAM_SO_SCRIPT)"):
            continue
        bl, campo = MAPA_PARAM[chave].split(".")
        ok(abs(P[bl][campo] - valor) <= 1e-15 * max(1.0, abs(valor)), f"PARAM do script: {chave} = {valor}, arquivo {MAPA_PARAM[chave]} = {P[bl][campo]}")

    # ------------------------------------------------ 6. pré-selo
    if pre_selo:
        for (bl, campo), st in status_efetivo(P).items():
            if st != "decidido" and not (st == "definido_no_selo" and f"{bl}.{campo}" in SO_NO_DIA):
                erros.append(f"pré-selo: {bl}.{campo} ainda está {st} (só os campos de SO_NO_DIA podem não estar decidido)")

        def nulos(v, caminho):
            if v is None:
                erros.append(f"pré-selo: {caminho} é null")
            elif isinstance(v, dict):
                for k, x in v.items():
                    if not k.startswith("_"):
                        nulos(x, f"{caminho}.{k}")
            elif isinstance(v, list):
                for i, x in enumerate(v):
                    nulos(x, f"{caminho}[{i}]")

        for nome, bloco in blocos(P):
            nulos(bloco, nome)

    rel.update(cf=cf, alfa=alfa, m_plan=m_plan, m_inj=m_inj, n=n, tp=tp, lo=lo, hi=hi, ex=ex, poder=poder,
               p_passa=p_passa, p_cob=p_cob, C_rct=C_rct_ideal, C_apt=C_apt_ideal, ht=ht,
               alarmes=alarmes_rct + alarmes_apt, alarmes_20=alarmes_rct_20, cortes=ta["n_cortes_energia"],
               p_sup=p_sup, ots=ots, tr=tr, ex_fim=ex_fim, ex_r=ex_r, kmin=kmin, kmax=kmax, rmax=rmax, ciclos_cal=cal["ciclos_calendario"],
               cifras=REGISTROS_TLOCK_POR_CICLO * cal["ciclos_calendario"], cifrar_ms=P["tlock_implementacao"]["cifrar_ms_medio"],
               dias=cal["dias_coleta"], rmax_l=rmax_l, r2max=r2max)


# ---------------------------------------------------------------- mutações conhecidas
def _set(caminho, valor):
    def f(P):
        partes = caminho.split(".")
        alvo = P
        for p in partes[:-1]:
            alvo = alvo[p]
        alvo[partes[-1]] = valor(alvo[partes[-1]]) if callable(valor) else valor
    return f


def _seq(*fs):
    def f(P):
        for g in fs:
            g(P)
    return f


def _troca_hex(s, i):
    return s[:i] + ("0" if s[i] != "0" else "1") + s[i + 1:]


MUTACOES = [
    ("teto_desvios 1440", _set("tetos_perdas.teto_desvios", 1440)),
    ("teto_perdas 2880", _set("tetos_perdas.teto_perdas", 2880)),
    ("teto de lacre sem sorteio 500", _set("tetos_perdas.teto_lacre_sem_sorteio", 500)),
    ("limiar_T 30", _set("portao_validade.limiar_T_preditivo", 30.0)),
    ("eps_fracasso 9e-5", _set("regra_decisao.eps_fracasso", 9e-5)),
    ("n_cortes_energia 10", _set("teste_de_aceite.n_cortes_energia", 10)),
    ("fase da máscara 0", _set("ciclo.mascara_xor.fase_primeiro_bit", 0)),
    ("portão sem itens", _set("portao_validade.itens", [])),
    ("portão sem o item do T", _set("portao_validade.itens", lambda v: [x for x in v if "limiar_T_preditivo" not in x])),
    ("portão sem o item do compromisso", _set("portao_validade.itens", lambda v: [x for x in v if not x.startswith("compromisso")])),
    ("resultado_se_falhar sem compromisso", _set("portao_validade.resultado_se_falhar", lambda v: v.replace("compromisso, ", ""))),
    ("Sucesso promove secundária", _set("zonas.Sucesso", "portão aprovado e (Z_dec >= c_final ou Z de S1 >= c_final)")),
    ("Fracasso com eps_hat", _set("zonas.Fracasso", "portão aprovado, não é Sucesso, e eps_hat < eps_fracasso")),
    ("aberturas_permitidas 3", _set("abertura.aberturas_permitidas", 3)),
    ("quem_dispara alterado", _set("abertura.quem_dispara", "qualquer agente")),
    ("time_slides 1000 aleatórios", _set("regra_decisao.time_slides", "1000 deslocamentos aleatórios")),
    ("V_TS só k = 1..100", _set("regra_decisao.V_TS", "média de S_k^2 sobre os deslocamentos circulares k = 1 .. 100 da sequência de alvos")),
    ("estatística com os injetados", _set("regra_decisao.estatistica", "S = soma de s_i * d_i sobre os ciclos primários válidos; Z_dec = S / sqrt(V_dec)")),
    ("p reportado pelo p empírico", _set("regra_decisao.p_reportado", "p empírico dos time slides")),
    ("p empírico decide", _set("regra_decisao.p_empirico_decide", True)),
    ("alvo de PERGUNTA sem XOR", _set("alvo.PERGUNTA", "alvo_bit = LSB(randomness de R*); s = 2 * alvo_bit - 1")),
    ("injeção também em PERGUNTA", _set("injecao.bracos", ["PEDIDO", "PERGUNTA"])),
    ("painel sem restrição", _set("status_cego.nunca_mostra", [])),
    ("som de saída permitido", _set("fonte_de_bits.sem_som_de_saida", False)),
    ("sem fsync do diretório", _set("persistencia.fsync_diretorio_bloco", False)),
    ("log sem fsync no selo", _set("persistencia.fsync_log_apos_cada_registro", ["lacre", "sorteio"])),
    ("genese_unix + 3 s", _set("trava_de_tempo.genese_unix", lambda v: v + 3)),
    ("1 hex trocado na chave pública", _set("trava_de_tempo.chave_publica", lambda v: _troca_hex(v, 100))),
    ("1 hex trocado no meio da cadeia", _set("trava_de_tempo.cadeia", lambda v: _troca_hex(v, 30))),
    ("tetos_perdas promovido a decidido", _set("tetos_perdas._status", "decidido")),
    ("campo decidido novo nas zonas", _set("zonas.Sucesso_alternativo", "Z de S1 >= c_final")),
    ("deslocamento R* 17", _set("rodada_alvo.deslocamento_R_estrela", 17)),
    ("R0 de até 30 s", _set("rodada_alvo.max_idade_R0_s", 30)),
    ("prazo de fim de ciclo 50 s", _set("falha_tlock_prazo.prazo_cifragem_fim_ciclo_s", 50)),
    ("kappa_hat 50", _seq(_set("calibracao.kappa_hat", 50.0), _set("injecao_valores.k_inj", round(200 * math.sqrt(50))),
                          _set("injecao_valores.eps_inj", 2e-4 * math.sqrt(50)))),
    ("kappa_hat 0,3", _seq(_set("calibracao.kappa_hat", 0.3), _set("injecao_valores.k_inj", 200), _set("injecao_valores.eps_inj", 2e-4))),
    ("rho de lag 1 = 0,5", _set("calibracao.rho_lag1_ic_sup", 0.5)),
    ("cenário calibrado = A_ideal", _set("exame_de_admissao.cenario_calibrado", "A_ideal")),
    # rodada 2 da revisão do arquivo
    ("IC de 50% no rho de lag 1", _set("calibracao.regra_rho_lag1_ic_sup", lambda v: v.replace("bilateral de 95%", "de 50%"))),
    ("campo novo calibracao.kappa_hat_alternativo", _set("calibracao.kappa_hat_alternativo", 1.0)),
    ("campo novo tetos_perdas.teto_perdas_alternativo 2880", _set("tetos_perdas.teto_perdas_alternativo", 2880)),
    ("campo novo ots.folga_alternativa_s 0", _set("ots.folga_alternativa_s", 0)),
    ("campo tirado: regra_decisao.conjunto_V_SIL", lambda P: P["regra_decisao"].pop("conjunto_V_SIL") and P["regra_decisao"]["_status_por_campo"].pop("conjunto_V_SIL")),
    ("bloco novo", _set("regra_alternativa", {"_fonte": "x", "_status": "proposto", "alfa": 0.05})),
    ("regra de cálculo como definido_no_selo", _set("calibracao._status_por_campo.regra_kappa_hat", "definido_no_selo")),
    ("conjunto_V_SIL com |d| < 3 sigma", _set("regra_decisao.conjunto_V_SIL", "ciclos SILENCIO válidos com |d| < 3σ; V_SIL = M * (média de d^2 nesses ciclos)")),
    ("ordem_V_TS aleatória", _set("regra_decisao.ordem_V_TS", "os M ciclos de S em ordem aleatória; S_j = soma sobre i de s_((i + j) mod M) * d_i")),
    ("conjunto de S com os injetados", _set("regra_decisao.conjunto_S_V_rand_V_TS", "os mesmos M ciclos para S, V_rand e V_TS: PEDIDO e PERGUNTA de fonte física válidos, inclusive injetados")),
    ("kappa_max 50", _set("calibracao.kappa_max", 50.0)),
    ("rho_lag1_ic_sup_max 0,95", _set("calibracao.rho_lag1_ic_sup_max", 0.95)),
    ("lags 2 a 10 com teto 0,6", _set("calibracao.rho_lags_2_10_ic_sup_max", 0.6)),
    ("R^2 de previsão com teto 0,5", _set("calibracao.r2_previsao_lags_1_10_max", 0.5)),
    ("lag 3 com IC sup 0,5 na medida", _seq(_set("calibracao.rho_lag1_ic_sup", 0.1),
                                            _set("calibracao.autocorrelacao_d_entre_ciclos",
                                                 {"K": 1440, "rho": [0.05, 0.0, 0.45] + [0.0] * 7, "ic_sup": [0.1, 0.05, 0.5] + [0.05] * 7}))),
    ("memória longa: 0,12 em todos os lags", _seq(_set("calibracao.rho_lag1_ic_sup", 0.17),
                                                   _set("calibracao.autocorrelacao_d_entre_ciclos",
                                                        {"K": 1440, "rho": [0.12] * 10, "ic_sup": [0.17] * 10}))),
    ("modelo de ruído d iid N(0,1)", _set("exame_de_admissao.modelo_ruido_calibrado", "d iid N(0,1)")),
    ("convenção do LSB pelo bit mais significativo", _set("alvo.convencao_lsb", "LSB = int(randomness_hex[:2], 16) >> 7, o bit mais significativo do primeiro byte, com a assinatura BLS verificada")),
    ("cenário calibrado = B_inflada_4x", _set("exame_de_admissao.cenario_calibrado", "B_inflada_4x")),
    ("min_cruzam_poder 50", _set("exame_de_admissao.min_cruzam_poder", 50)),
    ("eps_sup com 1,0 EP", _set("regra_decisao.eps_sup", "eps_hat + 1.0 * EP")),
    ("estimativa com V_bin", _set("regra_decisao.estimativa", "eps_hat = S / (M * n); EP = sqrt(V_bin) / (M * n)")),
    ("V_SIL pela mediana", _set("regra_decisao.V_SIL", "M * mediana de d^2 nos ciclos SILENCIO")),
    ("V_rand só nos PEDIDO", _set("regra_decisao.V_rand", "soma de d_i^2 nos ciclos PEDIDO")),
    ("T só sobre PEDIDO", _set("portao_validade.estatistica_T", lambda v: v.replace("PEDIDO não marcados e PERGUNTA", "PEDIDO não marcados"))),
    ("V_dec dos injetados só com V_bin", _set("portao_validade.V_dec_injetados", "V_bin = M_inj * n / 4")),
    ("alvo de PEDIDO escolhido depois", _set("alvo.PEDIDO", "s = direção pedida, escolhida na abertura")),
    ("rejeição automática afrouxada", _set("rodada_alvo.rejeicao_automatica", "o placar descarta todo ciclo cujo selo seja mais de 60 s posterior a horario(R*)")),
    ("R_fim sem a folga do OTS", _set("trava_de_tempo.regra_rodada_liberacao", "R_fim = menor r com genese_unix + (r - 1) * periodo_s >= fim_coleta_unix")),
    ("R0 velho vira lacuna", _set("rodada_alvo.regra_frescor_R0", lambda v: v.replace("contada como desvio", "contada como lacuna"))),
    ("falha do fim de ciclo vira lacuna", _set("falha_tlock_prazo.regra_fim_ciclo", lambda v: v.replace("conta como desvio", "conta como lacuna"))),
    ("bloco reprovado decidido depois da abertura", _set("health_tests.bloco_reprovado", "marcado inválido na abertura, conforme o resultado")),
    ("painel mostra d assinado", _set("status_cego.nunca_mostra", lambda v: [x for x in v if x != "d assinado"])),
    ("quem dispara: qualquer agente", _set("abertura.quem_dispara", "qualquer agente com acesso ao log")),
    ("folga dos blocos do OTS 0", _set("ots.folga_horario_blocos_s", 0)),
    ("f_ots 7201 com latência medida de 3600 s", _seq(_set("ots.f_ots_s", 7201), _set("ots.latencia_ots_max_s", 3600))),
]
# Mutações que só a trava pega (status, chaves, ou texto decidido sem checagem de sentido); as demais
# têm de reprovar também com as travas desligadas.
SO_TRAVA = {
    "tetos_perdas promovido a decidido", "campo decidido novo nas zonas", "campo novo calibracao.kappa_hat_alternativo",
    "campo novo tetos_perdas.teto_perdas_alternativo 2880", "campo novo ots.folga_alternativa_s 0", "bloco novo",
    "campo tirado: regra_decisao.conjunto_V_SIL",
}


def testar_mutacoes(P, S, PARAM):
    """Devolve (n com travas, n sem travas, passaram com travas, passaram sem travas)."""
    base, _, _ = validar(P, S, PARAM)
    if base:
        return None, None, [], []
    passaram, passaram_sem = [], []
    n_sem = 0
    for desc, f in MUTACOES:
        Q = copy.deepcopy(P)
        f(Q)
        e, _, _ = validar(Q, S, PARAM)
        if not e:
            passaram.append(desc)
        if desc not in SO_TRAVA:
            n_sem += 1
            e2, _, _ = validar(Q, S, PARAM, checar_travas=False)
            if not e2:
                passaram_sem.append(desc)
    return len(MUTACOES), n_sem, passaram, passaram_sem


# ---------------------------------------------------------------- execução
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    desconhecidas = flags - {"--pre-selo", "--imprimir-travas"}
    if desconhecidas:
        print(f"ERRO: opção desconhecida {sorted(desconhecidas)}")
        sys.exit(1)
    arq = Path(args[0]) if args else RAIZ / "config" / "parametros-porteiro.json"
    try:
        P = json.loads(arq.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERRO: não consegui ler {arq.name}: {e}")
        sys.exit(1)

    if "--imprimir-travas" in flags:
        trav, stat, chaves = travas_atuais(P)
        print(f"# gerado por --imprimir-travas a partir da versão {P.get('versao')}")
        print("TRAVAS = {")
        for k in sorted(trav):
            print(f"    {k!r}: {trav[k]!r},")
        print("}")
        print("STATUS_REF = {")
        for k in sorted(stat):
            print(f"    {k!r}: {stat[k]!r},")
        print("}")
        print("CHAVES_REF = {")
        for k in sorted(chaves):
            print(f"    {k!r}: {chaves[k]!r},")
        print("}")
        return

    pre = "--pre-selo" in flags
    try:
        S = SAIDA.read_text(encoding="utf-8")
    except OSError:
        print(f"ERRO: não achei {SAIDA.relative_to(RAIZ)}")
        sys.exit(1)
    try:
        PARAM = ler_param_script()
    except (OSError, ValueError, SyntaxError) as e:
        print(f"ERRO: não consegui ler o PARAM de {SCRIPT_PODER.relative_to(RAIZ)}: {e}")
        sys.exit(1)

    nome = arq.resolve().relative_to(RAIZ) if arq.resolve().is_relative_to(RAIZ) else arq.name
    print(f"Arquivo: {nome}  versão {P.get('versao')}" + ("  [modo pré-selo]" if pre else ""))
    erros, pendencias, R = validar(P, S, PARAM, pre_selo=pre)

    if "cf" in R:
        print()
        print("Contas derivadas (conferidas nesta execução):")
        cf = R["cf"]
        print(f"  P(Z >= {cf}) = {sf(cf):.6f} <= alfa {R['alfa']}; com {round(cf - 0.001, 3)}: {sf(round(cf - 0.001, 3)):.6f}")
        print(f"  M planejado = {R['m_plan']}, injetados = {R['m_inj']}, M sem injeção = {R['m_plan'] - R['m_inj']}, N = {(R['m_plan'] - R['m_inj']) * R['n']:.4e} bits")
        tp = R["tp"]
        print(f"  tetos: desvios {tp['teto_desvios']}, perdas {tp['teto_perdas']}, lacre sem sorteio {tp['teto_lacre_sem_sorteio']} (de {R['ciclos_cal']} ciclos)")
        print(f"  calibração: aceite com kappa_hat em [{R['kmin']}, {R['kmax']}] e rho de lag 1 (IC sup.) <= {R['rmax']}")
        print(f"  calibração, lags 2 a 10: IC sup. <= {R['rmax_l']}; R^2 de previsão dos lags 1 a 10 <= {R['r2max']}")
        print(f"  tlock na coleta: {REGISTROS_TLOCK_POR_CICLO} registros x {R['ciclos_cal']} ciclos ({R['dias']} dias) = {R['cifras']} cifras; "
              f"x {R['cifrar_ms']} ms = {R['cifras'] * R['cifrar_ms'] / 60000:.1f} min de CPU")
        print("  k_inj = round(200 sqrt(max(1, kappa_hat))): " + ", ".join(f"{kk} -> {round(200 * math.sqrt(max(1.0, kk)))}" for kk in (1.0, 1.3, 2.0, 4.0)))
        ex = R["ex"]
        print(f"  exame: intervalo nulo {R['lo']} a {R['hi']}; poder com eps {ex['eps_poder_base']} = {R['poder']:.4f}, P(>= {ex['min_cruzam_poder']} de {ex['n_poder']}) = {R['p_passa']:.4f}; "
              f"P(cobertura reprova pipeline correto) = {R['p_cob']:.4f}")
        print(f"  ciclo: R0 com até {R['idade']} s -> R* - lacre >= {R['janela_min']} s; geração {R['geracao_s']:.2f} s; prazo do tlock do sorteio {R['prazo']} s, "
              f"sobra para selar {R['margem']:.1f} s; prazo do registro de fim de ciclo {R['prazo_fim']} s")
        print(f"  health tests (fonte ideal, H = 1): corte da repetição {R['C_rct']}; corte da proporção (W = {R['ht']['janela_apt']}) {R['C_apt']}; "
              f"falsos alarmes esperados na coleta: {R['alarmes']:.3g} (com alfa = 2^-20 seriam ~{R['alarmes_20']:.0f} só na repetição)")
        print(f"  teste de aceite: {R['cortes']} cortes sem falha -> p_sup = {R['p_sup']:.3f}")
        print(f"  R_fim = ceil((fim + {R['ots']['f_ots_s']} - {R['tr']['genese_unix']}) / {R['tr']['periodo_s']}) + 1; exemplo com fim = {R['ex_fim']}: R_fim = {R['ex_r']}")
        if "hash_cadeia" in R:
            print(f"  hash da cadeia recomputado = {R['hash_cadeia']} ({'igual' if R['hash_cadeia'] == R['tr']['cadeia'] else 'DIFERENTE'} à cadeia)")

    print()
    print(f"Itens que não estão 'decidido' ({len(pendencias)}):")
    for st in ("proposto", "pendente_verificacao", "definido_no_selo"):
        itens = [p for s, p in pendencias if s == st]
        print(f"  {st} ({len(itens)}): " + (", ".join(itens) if itens else "-"))

    n_mut, n_sem, passaram, passaram_sem = testar_mutacoes(P, S, PARAM)
    print()
    if n_mut is None:
        print("Teste de mutações: não rodou (o arquivo base já reprova)")
    else:
        print(f"Teste de mutações: {n_mut - len(passaram)} de {n_mut} reprovadas com as travas; "
              f"{n_sem - len(passaram_sem)} de {n_sem} reprovadas sem as travas (só a checagem de sentido)")
        for d in passaram:
            erros.append(f"mutação não detectada: {d}")
        for d in passaram_sem:
            erros.append(f"mutação não detectada sem as travas (falta checagem de sentido): {d}")

    print()
    if erros:
        print(f"REPROVADO: {len(erros)} erro(s)")
        for e in erros:
            print(f"  - {e}")
        sys.exit(1)
    if pre:
        print("PRONTO PARA SELAR: 0 erros, nenhum null, todo campo decidido salvo os de SO_NO_DIA (preenchidos)")
    else:
        print(f"CONSISTENTE: 0 erros; {len(pendencias)} item(ns) não decidido(s) (não bloqueiam esta validação; "
              f"bloqueiam o selo: rode --pre-selo antes do /selar --tipo parametros)")


# ---------------------------------------------------------------- travas (gerado por --imprimir-travas)
# gerado por --imprimir-travas a partir da versão 0.3.0
TRAVAS = {
    'abertura.aberturas_permitidas': '6b86b273ff34fce1',
    'abertura.antes_do_Z': '01013c45f49775f0',
    'abertura.quem_dispara': '34c29e27bdd7220b',
    'alvo.PEDIDO': '4523ca5e0bc061aa',
    'alvo.PERGUNTA': 'dfeb8c2b560b4ae8',
    'alvo.SILENCIO': 'c04cfe23f986cc0c',
    'alvo.s_mais_1_significa': 'c29d7624495f56cc',
    'alvo.s_valores': '1a51d170d9dc3ba4',
    'alvo.verificacao_independente': '6bc3eb8c3522fde8',
    'banco_chamadas.n_textos_aprox': 'd59eced1ded07f84',
    'banco_chamadas.regra': 'e754f1b9f9cf5b9f',
    'bracos.bracos_primarios': 'bd37118577bee63f',
    'bracos.fracao_marcados_pedido': 'a888fe9e2469182b',
    'bracos.fracao_pedido': '221764976efe0413',
    'bracos.fracao_primario': 'b4af4e0d40391d3a',
    'bracos.fracao_prng': '7932a07a8cbc0885',
    'bracos.fracao_silencio': 'a30a043314fa8929',
    'bracos.fracoes': '8b17cd88e5b21707',
    'bracos.gerador_do_sorteio': 'e26e295461e2ebc7',
    'bracos.o_que_se_sorteia': '1eae5e49d640d061',
    'calendario.ciclos_calendario': '5be21fec7f4c958e',
    'calendario.dias_coleta': '4a44dc15364204a8',
    'calendario.fim': '94579ed29e21a07a',
    'calendario.sem_olhada_intermediaria': 'b5bea41b6c623f7c',
    'calibracao.regra_autocorrelacao': '44af87d46884e306',
    'calibracao.regra_kappa_hat': '61967f3e5c06a045',
    'ciclo.bit_usado': '70c8694199889595',
    'ciclo.ciclos_por_dia': 'a4ff3ad278c7b057',
    'ciclo.duracao_s': '39fa9ec190eee7b6',
    'ciclo.mascara_xor': '01c9f6bd136b0b90',
    'ciclo.n_bits_por_ciclo': '6cce36d9f8a9e151',
    'ciclo.ordem_do_ciclo': '44d5614eb1b9db85',
    'ciclo.taxa_amostragem_hz': '5d1dbce82e135ab8',
    'exame_de_admissao.cenarios_estresse': '65ffc3ab0768ddb2',
    'exame_de_admissao.eps_cobertura': '0216a784d21a97b5',
    'exame_de_admissao.eps_poder_base': '4ff8a62e69999c22',
    'exame_de_admissao.eps_poder_formula': '6638928c4a4a9253',
    'exame_de_admissao.intervalo_nulo': '6739325d0f33941c',
    'exame_de_admissao.max_fracasso_cobertura': '4fc82b26aecb47d2',
    'exame_de_admissao.min_cruzam_poder': 'ad48ff99415b2f00',
    'exame_de_admissao.n_cobertura': 'ad57366865126e55',
    'exame_de_admissao.n_exp_nulos_exame': '0f8eb4b72b6e0c9e',
    'exame_de_admissao.n_poder': 'ad57366865126e55',
    'exame_de_admissao.referencia_pergunta': 'd13a69c1b6b63c1f',
    'exame_de_admissao.teto_estresse': '0b918943df0962bc',
    'falha_tlock.conta_como': '81295d7815f22908',
    'falha_tlock.regra': '72248e27b2b0b2bf',
    'falha_tlock.taxa_de_falha': '32e377747bbee5cd',
    'fonte_de_bits.fase_de_teste_do_pipeline': '220d076c861cbacc',
    'fonte_de_bits.plano_b': 'babca24de6ca002f',
    'fonte_de_bits.primaria': '2b4477997466a33b',
    'fonte_de_bits.proibido_como_fonte': '24a1c775c2b97be0',
    'fonte_de_bits.sem_som_de_saida': 'b5bea41b6c623f7c',
    'injecao.bracos': 'ff5f379247d56645',
    'injecao.contagem_medida': 'f90236379ace0455',
    'injecao.eps_injecao': 'aa63f092f4070e5c',
    'injecao.eps_injecao_formula': '7eb80f6b07f1c749',
    'injecao.fracao_marcados_pedido': 'a888fe9e2469182b',
    'injecao.k_inj_base': '27badc983df1780b',
    'injecao.k_inj_formula': 'dd78af15b51d3f4c',
    'injecao.onde': '1943d7b149253eb3',
    'injecao.portao_ic_bilateral': 'b45898ec08623bcb',
    'injecao.z_ic_injecao': '86a2aa28766fff38',
    'injecao_valores.regra': 'd8f6930aa735b783',
    'persistencia.cifra_bloco': '8e39759f121d32b8',
    'persistencia.copia_redundante': 'cfa46a11b1d0db0d',
    'persistencia.fsync_arquivo_bloco': 'b5bea41b6c623f7c',
    'persistencia.fsync_diretorio_bloco': 'b5bea41b6c623f7c',
    'persistencia.fsync_log_apos_cada_registro': 'c0f5837b2876383e',
    'persistencia.regra_caminho_log': 'bd9d7de3cc28e66e',
    'persistencia.regra_recuperacao': '57f99b7ce40d73fb',
    'portao_validade.calculado_antes_do_Z': 'b5bea41b6c623f7c',
    'portao_validade.estatistica_T': '1c5d77884de81e19',
    'portao_validade.itens': 'e6c465c193ed5a67',
    'portao_validade.limiar_T_preditivo': 'a416ea84421fa7e1',
    'portao_validade.resultado_se_falhar': 'd0ffb33d77f00fca',
    'portao_validade.tentativas_anteriores': '8973e4cdd7a45a6c',
    'referencias_eps.eps_pear': 'e539aebac7fd2ed8',
    'referencias_eps.eps_portreg': '5a9530d3c6d5faad',
    'regra_decisao.V_SIL': '7ecb4240bdd9fff1',
    'regra_decisao.V_TS': '97fd511701c4a5bd',
    'regra_decisao.V_bin': 'dcf25d9f2b3c3248',
    'regra_decisao.V_dec': '8898f411a3324e56',
    'regra_decisao.V_rand': '906fef5c2fd5841a',
    'regra_decisao.alfa': '07e17407c7918077',
    'regra_decisao.c_final': 'f1fdc1e70753e217',
    'regra_decisao.d_por_ciclo': '220403b6ebb2426a',
    'regra_decisao.eps_fracasso': '0216a784d21a97b5',
    'regra_decisao.eps_sup': 'e414e1f341eec342',
    'regra_decisao.estatistica': '88fe2a6648d26d6f',
    'regra_decisao.estimativa': '18309daefc22438a',
    'regra_decisao.olhadas': '5feceb66ffc86f38',
    'regra_decisao.p_empirico_decide': 'fcbcf165908dd18a',
    'regra_decisao.p_reportado': '64b015b6eff8ec42',
    'regra_decisao.teste': '0eddf90e077445cd',
    'regra_decisao.time_slides': '2a30d3d0a516f36b',
    'regra_decisao.z_eps_sup': 'c169b5419799f1e8',
    'rodada_alvo.horario_rodada': '405036d8f5d9f483',
    'rodada_alvo.rejeicao_automatica': 'ab1bcb4974a355fc',
    'secundarias.lista': '1671b47f9eec38c3',
    'secundarias.rotulo': 'aa4f121df2a1622e',
    'secundarias.s4_n_oficial_max': '6cce36d9f8a9e151',
    'secundarias.s4_n_oficial_min': '40510175845988f1',
    'status_cego.nunca_mostra': 'a8815ab25f94582c',
    'tamanho.ciclos_injetados_esperados': '4a8596a7790b5ca9',
    'tamanho.ciclos_primarios_planejados': '475416c10cbf4230',
    'tamanho.ciclos_primarios_por_dia': '8f97d9164b8fa131',
    'tamanho.ciclos_primarios_sem_injecao': '0f68382292ad8876',
    'tamanho.ciclos_silencio_planejados': '8b34042b7a96b3ba',
    'tamanho.fracao_injetada': 'a7e46abf169710b3',
    'tamanho.n_bits_planejado': '8487b1f3d6c8b586',
    'tamanho.n_bits_primario_sem_injecao': '2904e9ac5581462f',
    'teste_de_aceite.intervalo_fracao_marcados': 'b45898ec08623bcb',
    'teste_de_aceite.janela_cortes': '1e4dc34f0cbcf1a7',
    'teste_de_aceite.janela_cortes_pos_selo_s': 'ef2d127de37b942b',
    'teste_de_aceite.n_ciclos_injetor_ponta_a_ponta_min': '81a83544cf93c245',
    'teste_de_aceite.n_cortes_energia': '39fa9ec190eee7b6',
    'teste_de_aceite.partes': '5bfca9de054bf346',
    'teste_de_aceite.predeterminacao_execucoes': 'd4735e3a265e16ee',
    'teste_de_aceite.selo_sem_bloco_permitidos': '5feceb66ffc86f38',
    'trava_de_tempo.beacon_id': '7444f77794d081a9',
    'trava_de_tempo.cadeia': '39fee4d879f03f05',
    'trava_de_tempo.chave_publica': 'd4c4a49bdbb154de',
    'trava_de_tempo.chave_publica_no_codigo': 'cfad3a3a2ee00f8f',
    'trava_de_tempo.esquema': 'd52f71c58dd99f87',
    'trava_de_tempo.genese_unix': '59668be230dd258b',
    'trava_de_tempo.group_hash': '8d5151be663dbaea',
    'trava_de_tempo.periodo_s': '4e07408562bedb8b',
    'trava_de_tempo.regra_rodada_liberacao': '62b11a980ec80cca',
    'trava_de_tempo.rodadas_de_liberacao_permitidas': '6b86b273ff34fce1',
    'zonas.Fracasso': '4eed5d92fea0e542',
    'zonas.Inconclusivo': '7b4f78d8028a1bb9',
    'zonas.Invalido': '5ce086855a6b8ac1',
    'zonas.Sucesso': '32aca848f1ce8ce3',
    'zonas.frase_obrigatoria': 'bb2d78eca69223f0',
    'zonas.ordem': '22b0fdde23e374bd',
    'zonas.publicacao': '7bb7c217762c42b7',
}
STATUS_REF = {
    'abertura': 'decidido',
    'alvo': 'decidido',
    'alvo.convencao_lsb': 'proposto',
    'banco_chamadas': 'definido_no_selo',
    'banco_chamadas.n_textos_aprox': 'decidido',
    'banco_chamadas.regra': 'decidido',
    'bracos': 'decidido',
    'bracos_detalhe': 'proposto',
    'calendario': 'decidido',
    'calendario_datas': 'definido_no_selo',
    'calendario_datas.regra_ciclo_k': 'proposto',
    'calendario_datas.regra_fim': 'proposto',
    'calendario_datas.regra_inicio': 'proposto',
    'calendario_datas.regra_slot': 'proposto',
    'calendario_datas.tolerancia_lacre_s': 'proposto',
    'calibracao': 'definido_no_selo',
    'calibracao.alfa_compat_ar1': 'proposto',
    'calibracao.autocorrelacao_d_entre_ciclos': 'definido_no_selo',
    'calibracao.criterio_reprovacao': 'proposto',
    'calibracao.formato_autocorrelacao': 'proposto',
    'calibracao.h_min_por_bit': 'definido_no_selo',
    'calibracao.h_min_por_bit_min': 'proposto',
    'calibracao.kappa_hat': 'definido_no_selo',
    'calibracao.kappa_max': 'proposto',
    'calibracao.kappa_min': 'proposto',
    'calibracao.r2_previsao_lags_1_10_max': 'proposto',
    'calibracao.regra_autocorrelacao': 'decidido',
    'calibracao.regra_h_min': 'proposto',
    'calibracao.regra_kappa_hat': 'decidido',
    'calibracao.regra_r2_previsao': 'proposto',
    'calibracao.regra_rho_lag1_ic_sup': 'proposto',
    'calibracao.rho_lag1_ic_sup': 'definido_no_selo',
    'calibracao.rho_lag1_ic_sup_max': 'proposto',
    'calibracao.rho_lags_2_10_ic_sup_max': 'proposto',
    'calibracao.teste_compat_ar1': 'proposto',
    'ciclo': 'decidido',
    'exame_de_admissao': 'decidido',
    'exame_de_admissao.cenario_calibrado': 'proposto',
    'exame_de_admissao.cenario_referencia': 'proposto',
    'exame_de_admissao.modelo_ruido_calibrado': 'proposto',
    'exame_de_admissao_comandos': 'definido_no_selo',
    'exame_de_admissao_comandos.marcadores_analisador': 'proposto',
    'exame_de_admissao_comandos.marcadores_simulador': 'proposto',
    'falha_tlock': 'decidido',
    'falha_tlock_prazo': 'proposto',
    'fonte_de_bits': 'decidido',
    'health_tests': 'proposto',
    'injecao': 'decidido',
    'injecao_valores': 'definido_no_selo',
    'injecao_valores.regra': 'decidido',
    'limiar_league': 'pendente_verificacao',
    'ots': 'pendente_verificacao',
    'persistencia': 'decidido',
    'persistencia.caminho_log': 'definido_no_selo',
    'persistencia.fsync_macos': 'pendente_verificacao',
    'portao_validade': 'decidido',
    'portao_validade.V_dec_injetados': 'proposto',
    'referencias_eps': 'decidido',
    'regra_decisao': 'decidido',
    'regra_decisao.conjunto_S_V_rand_V_TS': 'proposto',
    'regra_decisao.conjunto_V_SIL': 'proposto',
    'regra_decisao.ordem_V_TS': 'proposto',
    'rodada_alvo': 'pendente_verificacao',
    'rodada_alvo.horario_rodada': 'decidido',
    'rodada_alvo.max_idade_R0_s': 'proposto',
    'rodada_alvo.prova_do_horario_do_selo': 'definido_no_selo',
    'rodada_alvo.regra_frescor_R0': 'proposto',
    'rodada_alvo.rejeicao_automatica': 'decidido',
    'secundarias': 'decidido',
    'secundarias.s4_distribuicao_n_oficial': 'proposto',
    'status_cego': 'decidido',
    'status_cego.cadencia_s': 'proposto',
    'status_cego.janela_h': 'proposto',
    'tamanho': 'decidido',
    'teste_de_aceite': 'decidido',
    'tetos_perdas': 'proposto',
    'tlock_implementacao': 'pendente_verificacao',
    'trava_de_tempo': 'definido_no_selo',
    'trava_de_tempo.beacon_id': 'decidido',
    'trava_de_tempo.cadeia': 'decidido',
    'trava_de_tempo.chave_publica': 'decidido',
    'trava_de_tempo.chave_publica_no_codigo': 'decidido',
    'trava_de_tempo.esquema': 'decidido',
    'trava_de_tempo.genese_unix': 'decidido',
    'trava_de_tempo.group_hash': 'decidido',
    'trava_de_tempo.periodo_s': 'decidido',
    'trava_de_tempo.regra_rodada_liberacao': 'decidido',
    'trava_de_tempo.rodada_liberacao': 'definido_no_selo',
    'trava_de_tempo.rodadas_de_liberacao_permitidas': 'decidido',
    'zonas': 'decidido',
}
CHAVES_REF = {
    'abertura': ['aberturas_permitidas', 'antes_do_Z', 'quem_dispara'],
    'alvo': ['PEDIDO', 'PERGUNTA', 'SILENCIO', 'convencao_lsb', 's_mais_1_significa', 's_valores', 'verificacao_independente'],
    'banco_chamadas': ['n_textos_aprox', 'regra', 'sha256_banco'],
    'bracos': ['bracos_primarios', 'fracao_marcados_pedido', 'fracao_pedido', 'fracao_primario', 'fracao_prng', 'fracao_silencio', 'fracoes', 'gerador_do_sorteio', 'o_que_se_sorteia'],
    'bracos_detalhe': ['prng_algoritmo', 'prng_fracao_subtipo_pedido', 'prng_semente_bytes', 'prng_semente_origem', 'prng_subtipo'],
    'calendario': ['ciclos_calendario', 'dias_coleta', 'fim', 'sem_olhada_intermediaria'],
    'calendario_datas': ['fim_coleta_unix', 'inicio_coleta_unix', 'regra_ciclo_k', 'regra_fim', 'regra_inicio', 'regra_slot', 'tolerancia_lacre_s'],
    'calibracao': ['alfa_compat_ar1', 'autocorrelacao_d_entre_ciclos', 'criterio_reprovacao', 'formato_autocorrelacao', 'h_min_por_bit', 'h_min_por_bit_min', 'kappa_hat', 'kappa_max', 'kappa_min', 'r2_previsao_lags_1_10_max', 'regra_autocorrelacao', 'regra_h_min', 'regra_kappa_hat', 'regra_r2_previsao', 'regra_rho_lag1_ic_sup', 'rho_lag1_ic_sup', 'rho_lag1_ic_sup_max', 'rho_lags_2_10_ic_sup_max', 'teste_compat_ar1'],
    'ciclo': ['bit_usado', 'ciclos_por_dia', 'duracao_s', 'mascara_xor', 'n_bits_por_ciclo', 'ordem_do_ciclo', 'taxa_amostragem_hz'],
    'exame_de_admissao': ['cenario_calibrado', 'cenario_referencia', 'cenarios_estresse', 'eps_cobertura', 'eps_poder_base', 'eps_poder_formula', 'intervalo_nulo', 'max_fracasso_cobertura', 'min_cruzam_poder', 'modelo_ruido_calibrado', 'n_cobertura', 'n_exp_nulos_exame', 'n_poder', 'referencia_pergunta', 'teto_estresse'],
    'exame_de_admissao_comandos': ['arquivo_analisador', 'comando_analisador', 'comando_simulador', 'marcadores_analisador', 'marcadores_simulador', 'sha256_analisador'],
    'falha_tlock': ['conta_como', 'regra', 'taxa_de_falha'],
    'falha_tlock_prazo': ['contado_a_partir_de', 'margem_minima_selo_s', 'prazo_cifragem_fim_ciclo_s', 'prazo_retry_tlock_s', 'regra_fim_ciclo'],
    'fonte_de_bits': ['fase_de_teste_do_pipeline', 'plano_b', 'primaria', 'proibido_como_fonte', 'sem_som_de_saida'],
    'health_tests': ['alfa_falso_alarme_log2', 'bloco_reprovado', 'janela_apt', 'teste_proporcao_adaptativa', 'teste_repeticao'],
    'injecao': ['bracos', 'contagem_medida', 'eps_injecao', 'eps_injecao_formula', 'fracao_marcados_pedido', 'k_inj_base', 'k_inj_formula', 'onde', 'portao_ic_bilateral', 'z_ic_injecao'],
    'injecao_valores': ['eps_inj', 'k_inj', 'regra'],
    'limiar_league': ['data_lancamento', 'group_size_info_2026_12_11', 'n_lancamento', 'piso_pela_especificacao_n20', 't_atual', 't_lancamento'],
    'ots': ['cliente', 'f_ots_s', 'folga_horario_blocos_s', 'latencia_ots_max_s', 'regra_cobertura'],
    'persistencia': ['caminho_log', 'cifra_bloco', 'copia_redundante', 'fsync_arquivo_bloco', 'fsync_diretorio_bloco', 'fsync_log_apos_cada_registro', 'fsync_macos', 'regra_caminho_log', 'regra_recuperacao'],
    'portao_validade': ['V_dec_injetados', 'calculado_antes_do_Z', 'estatistica_T', 'itens', 'limiar_T_preditivo', 'resultado_se_falhar', 'tentativas_anteriores'],
    'referencias_eps': ['eps_pear', 'eps_portreg'],
    'regra_decisao': ['V_SIL', 'V_TS', 'V_bin', 'V_dec', 'V_rand', 'alfa', 'c_final', 'conjunto_S_V_rand_V_TS', 'conjunto_V_SIL', 'd_por_ciclo', 'eps_fracasso', 'eps_sup', 'estatistica', 'estimativa', 'olhadas', 'ordem_V_TS', 'p_empirico_decide', 'p_reportado', 'teste', 'time_slides', 'z_eps_sup'],
    'rodada_alvo': ['deslocamento_R_estrela', 'horario_rodada', 'max_idade_R0_s', 'prova_do_horario_do_selo', 'regra_frescor_R0', 'rejeicao_automatica'],
    'secundarias': ['lista', 'rotulo', 's4_distribuicao_n_oficial', 's4_n_oficial_max', 's4_n_oficial_min'],
    'status_cego': ['cadencia_s', 'janela_h', 'nunca_mostra'],
    'tamanho': ['ciclos_injetados_esperados', 'ciclos_primarios_planejados', 'ciclos_primarios_por_dia', 'ciclos_primarios_sem_injecao', 'ciclos_silencio_planejados', 'fracao_injetada', 'n_bits_planejado', 'n_bits_primario_sem_injecao'],
    'teste_de_aceite': ['intervalo_fracao_marcados', 'janela_cortes', 'janela_cortes_pos_selo_s', 'n_ciclos_injetor_ponta_a_ponta_min', 'n_cortes_energia', 'partes', 'predeterminacao_execucoes', 'selo_sem_bloco_permitidos'],
    'tetos_perdas': ['desvio', 'fracao_teto_desvios', 'fracao_teto_perdas', 'lacre_sem_sorteio', 'lacuna', 'perda', 'regra_contagem', 'teto_desvios', 'teto_lacre_sem_sorteio', 'teto_perdas', 'unidade'],
    'tlock_implementacao': ['cifrar_ms_medio', 'interop_tle_tlock_js', 'registro_tamanho_bytes', 'registro_tamanho_fixo', 'testada'],
    'trava_de_tempo': ['beacon_id', 'cadeia', 'chave_publica', 'chave_publica_no_codigo', 'esquema', 'genese_unix', 'group_hash', 'periodo_s', 'regra_rodada_liberacao', 'rodada_liberacao', 'rodadas_de_liberacao_permitidas'],
    'zonas': ['Fracasso', 'Inconclusivo', 'Invalido', 'Sucesso', 'frase_obrigatoria', 'ordem', 'publicacao'],
}

if __name__ == "__main__":
    main()
