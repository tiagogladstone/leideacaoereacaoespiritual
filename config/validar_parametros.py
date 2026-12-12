#!/usr/bin/env python3
"""Validador da fonte única de parâmetros do Porteiro (T-054).

Confere config/parametros-porteiro.json:
  1. estrutura: toda chave de topo sem '_' é "versao" ou um bloco (objeto); cada bloco com _fonte e
     _status válido; tipos e faixas. Uma chave de topo que não é objeto (ex.: "exclusoes": "...") reprova
     aqui, mesmo sem as travas, e um bloco novo reprova na trava de CHAVES_REF;
  2. travas (rodada 6, estruturais): TODO campo sem '_' de todo bloco, qualquer que seja o status
     (proposto, pendente_verificacao ou decidido), tem a impressão digital em TRAVAS_TEXTO (SHA-256
     do texto normalizado: Unicode NFC, espaços colapsados, chaves '_' de objetos aninhados fora,
     JSON canônico). Só os valores do dia (SO_NO_DIA) ficam fora, com checagem de formato. O status
     de cada bloco e campo tem de bater com STATUS_REF e o conjunto de chaves de cada bloco com
     CHAVES_REF. Qualquer mudança de texto ou valor, de status, ou um campo ou bloco a mais ou a menos
     reprova até alguém rodar --imprimir-travas --motivo "...", que grava um registro encadeado em
     config/travas-historico.jsonl (versionado) e imprime as travas novas para colar aqui. O
     validador reprova se as travas coladas não forem as do último registro do histórico, se a última
     linha do histórico não for a colada (HISTORICO_CABECA) ou se a cadeia estiver quebrada: nenhuma
     troca de texto passa sem motivo escrito e visível no git e no parecer do auditor-de-sinal antes
     do selo (T-073). O limite: quem edita o validador, o JSON e o histórico juntos, rodando o
     --imprimir-travas, passa; o que se garante é que a troca fica registrada com motivo, não que ela
     não aconteça;
  3. regras escritas que fabricariam positivo, esconderiam sinal ou quebrariam o cegamento, com
     mensagem própria (zonas, portão, V_dec e os conjuntos de cada variância, alvo e convenção do LSB
     com a rodada amarrada, injeção, calibração com o IC recalculado, autocorrelação na coleta com os
     tetos recalculados, prova do horário do selo item a item, exame e chamada fixa do analisador,
     abertura, painel, fonte, fsync, regra do slot, tetos). Esta camada vale sem as travas: o teste de
     mutações roda cada mutação fora de SO_TRAVA também com as travas desligadas. Ela confere frases
     e números que têm de estar lá; NÃO garante que nada foi acrescentado. Quem segura acréscimos e
     sinônimos ("com kappa local inferior a 2", "nos 95% centrais", "lacre de reposição") é a trava
     do item 2. A lista de palavras de exceção ou exclusão (BANIDAS) só gera aviso: ela não pega
     sinônimos e não é garantia;
  4. consistência interna: frações, tamanhos, tetos, fronteira 2,576 <-> alfa 0,005 (math.erfc),
     k_inj pela fórmula (inteiro), formato dos valores do dia quando preenchidos (inicio_coleta_unix
     inteiro em [2026-12-01, 2028-01-01), sha256_* hex de 64, arquivo_analisador relativo dentro do
     repositório e com o SHA-256 conferido no disco), faixa de aceite da calibração, rodada de
     liberação pela gênese e pelo período (quando há data), hash da cadeia drand recomputado a partir
     da chave pública, orçamento do ciclo (frescor de R0 e prazos do tlock), cortes dos health tests,
     intervalos binomiais do exame de admissão;
  5. concordância com analises/poder/regra_decisao_f1.saida.txt (lê o texto) e com o dicionário
     PARAM de analises/poder/regra_decisao_f1.py (lê pelo ast; não roda o script); o comentário de
     cada linha do PARAM cita o caminho e o status no arquivo, e os dois têm de bater;
  6. teste de mutações: aplica mutações conhecidas a cópias do arquivo e exige que cada uma reprove
     (todas com as travas; as que não estão em SO_TRAVA também sem as travas); controles positivos
     (valores do dia bem formados) têm de passar; e o histórico das travas é testado com cópias
     adulteradas (cadeia quebrada, travas coladas sem registro, registro sem motivo);
  7. lista os itens que não estão "decidido". Só os campos de SO_NO_DIA podem ficar como
     definido_no_selo.

Modos:
  python3 config/validar_parametros.py [--arquivo CAMINHO]             consistência + mutações
  python3 config/validar_parametros.py --pre-selo [--arquivo CAMINHO]  idem, e reprova se restar null
        ou qualquer campo que não esteja decidido, salvo os de SO_NO_DIA, que ficam definido_no_selo
        e preenchidos (exigido antes do /selar --tipo parametros, que passa --arquivo com uma cópia dos bytes)
  python3 config/validar_parametros.py --imprimir-travas --motivo "..."  só sobre
        config/parametros-porteiro.json: grava o registro em config/travas-historico.jsonl e imprime
        HISTORICO_CABECA, TRAVAS_TEXTO, STATUS_REF e CHAVES_REF para colar neste arquivo (subir a versão)
  O caminho só entra por --arquivo (o argumento posicional saiu na rodada 6: uma entrada, um jeito).

Código de saída: 0 se consistente (no modo normal, itens pendentes e avisos não reprovam); 1 se há erro.
Só biblioteca padrão.
"""
import argparse
import ast
import copy
import datetime
import hashlib
import json
import math
import re
import struct
import sys
import unicodedata
from pathlib import Path, PurePosixPath

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "analises" / "poder" / "regra_decisao_f1.saida.txt"
SCRIPT_PODER = RAIZ / "analises" / "poder" / "regra_decisao_f1.py"
ARQ_PADRAO = RAIZ / "config" / "parametros-porteiro.json"
HISTORICO = RAIZ / "config" / "travas-historico.jsonl"
MOTIVO_MIN = 20  # caracteres não brancos no --motivo
STATUS = {"decidido", "proposto", "pendente_verificacao", "definido_no_selo"}
CAMPOS_TRAVA = ["cadeia", "genese_unix", "periodo_s", "rodada_liberacao"]  # .claude/skills/abrir-lacre/abrir_lacre.py

# Valores fixados no Plano Mestre que não podem depender só do JSON.
CADEIA_PM = "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971"  # PM §7.1 item 1
DESLOCAMENTO_PM = 20  # PM §3.2 passo 1 (R* = R0 + 20); muda só se a T-149 decidir outro valor
NUNCA_MOSTRA_MIN = {"Z", "S", "d assinado", "condição", "direção", "polaridade", "marca de injeção"}  # PM §3.8, §7.1 item 6
KAPPA_MAX_PM = 4.0  # PM §3.9: as tabelas de chances vão até kappa = 4
Z975_IC = 1.96  # calibracao.regra_rho_lag1_ic_sup: ic_sup(h) >= rho(h) + 1,96 / sqrt(K - h) (Bartlett)
RHO_MAX_PM = 0.2  # PM §3.6 e §7.1: com rho <= 0,2 o atacante que conhece o portão fica em alfa <= 0,010
MIN_CRUZAM_PM = 95  # PM §3.8: >= 95 de 100 arquivos cruzam a fronteira no teste de poder
DEFASAGEM_MTP_MAX_S = 7200  # ots._nota (BIP 113: MTP ~1 h atrás do tempo real); a T-149 confere
REGISTROS_TLOCK_POR_CICLO = 2  # ciclo.ordem_do_ciclo: registro de sorteio e registro de fim de ciclo
# Os únicos campos que podem ficar como definido_no_selo: o valor só existe no dia (rodada 2 da revisão).
SO_NO_DIA = {
    "calibracao.kappa_hat", "calibracao.h_min_por_bit", "calibracao.autocorrelacao_d_entre_ciclos",
    "calibracao.rho_lag1_ic_sup", "injecao_valores.k_inj", "injecao_valores.eps_inj",
    "calendario_datas.inicio_coleta_unix", "calendario_datas.fim_coleta_unix",
    "trava_de_tempo.rodada_liberacao", "persistencia.caminho_log",
    "banco_chamadas.sha256_banco", "exame_de_admissao_comandos.arquivo_simulador",
    "exame_de_admissao_comandos.sha256_simulador", "exame_de_admissao_comandos.arquivo_analisador",
    "exame_de_admissao_comandos.sha256_analisador",
}
FSYNC_LOG_MIN = {"lacre", "sorteio", "selo"}  # PM §7.1 item 3 passo c
INICIO_MIN_UNIX = 1796083200  # 2026-12-01 00:00 UTC: antes disso o Porteiro não existia
INICIO_MAX_UNIX = 1830297600  # 2028-01-01 00:00 UTC (exclusivo): data implausível para a F1 (rodada 4)

# Cláusulas de exceção ou exclusão (rodada 4 da revisão do arquivo). Desde a rodada 6 a lista SÓ GERA
# AVISO: ela não pega sinônimos e não é garantia; quem segura o texto é TRAVAS_TEXTO. NUCLEO vale para
# todo campo guardado; EXTRA (condicionais, cortes e limiares) vale para os campos que descrevem conjuntos.
BANIDAS_NUCLEO = [r"exce[tçc]", r"\bsalvo\b", r"\bmenos\b", r"exclu", r"\|\s*d\s*\|", r"outlier", r"a não ser",
                  r"desde que", r"descart", r"remov", r"filtr", r"ignor", r"omit", r"desconsider", r"winsor",
                  r"\bapar[ae]", r"trunc"]
BANIDAS_EXTRA = [r"\bsó\b", r"\bsomente\b", r"\bapenas\b", r"\bcort[ea]", r"[<>≤≥]", r"σ", r"sigma", r"desvios? padr",
                 r"\bquando\b", r"\bse\b", r"\bcaso\b", r"\bsenão\b", r"\bsem\b", r"não entra", r"não conta",
                 r"não inclu", r"não soma", r"não vale", r"não se aplica", r"\bfora\b", r"maior(es)? que",
                 r"menor(es)? que", r"acima d", r"abaixo d", r"\bat[ée]\b", r"extrem", r"an[ôo]mal", r"at[íi]pic",
                 r"suspeit", r"satura", r"\bclip", r"\bescolh", r"crit[ée]rio", r"\bjulg", r"manual", r"substitu",
                 r"\btroc", r"\bmas\b", r"\bporém\b", r"\bcontudo\b", r"\bentretanto\b", r"\búltim", r"mediana",
                 r"percentil", r"quantil"]
# campo -> (frases da redação atual que podem conter palavra banida, lista fechada?)
GUARDADOS = {
    "regra_decisao.conjunto_V_SIL": (["sem nenhuma exclusão pelo valor de d"], False),
    "regra_decisao.ordem_V_TS": (["sem preencher lacunas"], False),
    "regra_decisao.conjunto_S_V_rand_V_TS": ([], False),
    "portao_validade.estatistica_T": (["do último ciclo selado", "PRNG fora",
                                       "passa se não houver primário perdido com registro de sorteio"], False),
    "calendario_datas.regra_slot": (["qualquer que seja o destino dele (selado, abandonado ou perdido): nenhum lacre posterior o substitui",
                                     "um lacre fora dessa janela, um segundo lacre no mesmo slot ou um lacre a partir de fim_coleta_unix "
                                     "não entra no primário, no T, na V_SIL nem nas secundárias, e conta como desvio",
                                     "o lacre do slot k+1 só acontece depois do selo ou do abandono do ciclo k",
                                     "o slot sem ciclo válido é perda"], False),
    "tetos_perdas.unidade": ([], False),
    "tetos_perdas.regra_contagem": (["sem decifrar nada"], False),
    "tetos_perdas.perda": (["só a falta de rodadas no registro público do drand não conta em teto nenhum"], False),
    "tetos_perdas.lacuna": (["perda com causa automática registrada:", "health test reprovado",
                             "queda de energia ou pane (log do sistema)", "drand fora do ar só com falta no registro público"], True),
    "tetos_perdas.desvio": (["rede local fora"], False),
    "tetos_perdas.lacre_sem_sorteio": (["sem registro de sorteio", "sem registro de falha da cifragem", "não aqui"], False),
}
# campos com só o núcleo (o texto usa condicionais legítimos)
GUARDADOS_NUCLEO = {"alvo.convencao_lsb": ["o bit menos significativo"],
                    "portao_validade.autocorrelacao_coleta": ["PRNG fora", "sem nenhuma exclusão pelo valor de d"],
                    "health_tests.bloco_reprovado": []}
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


def clausulas_banidas(texto, permitidas=(), fechado=False, extra=True):
    """Palavras de exceção ou exclusão no texto, fora das frases permitidas. Com fechado=True, o
    texto só pode ter as frases permitidas (e pontuação)."""
    resto = texto
    for fr in permitidas:
        resto = resto.replace(fr, " ")
    resto = resto.lower()
    achadas = [m.group(0) for pad in BANIDAS_NUCLEO + (BANIDAS_EXTRA if extra else []) for m in re.finditer(pad, resto)]
    if fechado and re.sub(r"[\s,;:.]", "", resto):
        achadas.append(f"texto fora da lista fechada: {resto.strip()!r}")
    return achadas


def normalizar(v):
    """Texto normalizado para a trava: Unicode NFC, espaços colapsados; chaves '_' (comentário) fora."""
    if isinstance(v, str):
        return " ".join(unicodedata.normalize("NFC", v).split())
    if isinstance(v, list):
        return [normalizar(x) for x in v]
    if isinstance(v, dict):
        return {normalizar(k): normalizar(x) for k, x in v.items() if not str(k).startswith("_")}
    return v


def normalizar_textos(v):
    """Como normalizar, mas mantém as chaves '_' (estrutura e status): é o que a checagem de sentido lê."""
    if isinstance(v, str):
        return " ".join(unicodedata.normalize("NFC", v).split())
    if isinstance(v, list):
        return [normalizar_textos(x) for x in v]
    if isinstance(v, dict):
        return {k: normalizar_textos(x) for k, x in v.items()}
    return v


def canonico(v):
    return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def impressao(v):
    """SHA-256 (64 hex) do JSON canônico do valor normalizado."""
    return hashlib.sha256(canonico(normalizar(v)).encode("utf-8")).hexdigest()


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
    """(TRAVAS_TEXTO, STATUS_REF, CHAVES_REF) do arquivo: impressão de todo campo fora de SO_NO_DIA, qualquer status."""
    trav = {f"{b}.{c}": impressao(P[b][c]) for (b, c) in status_efetivo(P) if f"{b}.{c}" not in SO_NO_DIA}
    stat, chaves = {}, {}
    for nome, bloco in blocos(P):
        stat[nome] = bloco.get("_status")
        for campo, stc in bloco.get("_status_por_campo", {}).items():
            stat[f"{nome}.{campo}"] = stc
        chaves[nome] = sorted(c for c in bloco if not c.startswith("_"))
    return trav, stat, chaves


def digest_travas(trav, stat, chaves):
    """SHA-256 das três referências juntas; é o que o histórico registra e o que o código tem de ter colado."""
    return hashlib.sha256(canonico({"TRAVAS_TEXTO": trav, "STATUS_REF": stat, "CHAVES_REF": chaves}).encode("utf-8")).hexdigest()


def conferir_historico(linhas, digest_codigo, cabeca_codigo):
    """Erros do histórico das travas (lista de linhas de texto, sem o '\\n'): cadeia, seq, motivo, último digest
    e SHA-256 da última linha (cabeca_codigo, colado no validador: protege também o último registro)."""
    erros, anterior = [], "0" * 64
    if not linhas:
        return ["histórico das travas vazio ou ausente (config/travas-historico.jsonl): rode --imprimir-travas --motivo"]
    for n, linha in enumerate(linhas, 1):
        try:
            r = json.loads(linha)
        except json.JSONDecodeError:
            erros.append(f"histórico: linha {n} não é JSON")
            break
        if not isinstance(r, dict):
            erros.append(f"histórico: linha {n} não é objeto")
            break
        if r.get("anterior") != anterior:
            erros.append(f"histórico: cadeia quebrada na linha {n} (anterior não é o SHA-256 da linha {n - 1})")
        if r.get("seq") != n:
            erros.append(f"histórico: seq {r.get('seq')} na linha {n}")
        if not isinstance(r.get("motivo"), str) or len("".join(r["motivo"].split())) < MOTIVO_MIN:
            erros.append(f"histórico: linha {n} sem motivo (mínimo {MOTIVO_MIN} caracteres não brancos)")
        anterior = hashlib.sha256(linha.encode("utf-8")).hexdigest()
    else:
        if r.get("sha256_travas") != digest_codigo:
            erros.append("histórico: as travas coladas no validador não são as do último registro de config/travas-historico.jsonl "
                         "(trava colada à mão, ou registro sem colar); rode --imprimir-travas --motivo e cole a saída")
        if anterior != cabeca_codigo:
            erros.append("histórico: o último registro de config/travas-historico.jsonl não é o que o validador tem colado "
                         "(HISTORICO_CABECA): registro reescrito ou acrescentado sem colar a saída do --imprimir-travas")
    return erros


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


def ler_comentarios_param():
    """{chave do PARAM: (caminho no JSON, status) citados no comentário da linha}, ou None se a linha não cita."""
    out, dentro = {}, False
    for linha in SCRIPT_PODER.read_text(encoding="utf-8").splitlines():
        if linha.startswith("PARAM = {"):
            dentro = True
            continue
        if dentro and linha.startswith("}"):
            break
        m = re.match(r'\s*"(\w+)":.*?#(.*)$', linha) if dentro else None
        if m:
            c = re.search(r"\b([a-z_]+\.[A-Za-z_0-9]+) \((decidido|proposto|pendente_verificacao|definido_no_selo)", m.group(2))
            out[m.group(1)] = (c.group(1), c.group(2)) if c else None
    return out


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

    pendencias, rel = [], {"avisos": []}
    P = normalizar_textos(P)  # a checagem de sentido lê o mesmo texto normalizado que a trava
    try:
        _validar(P, S, PARAM, pre_selo, checar_travas, ok, erros, pendencias, rel)
    except (KeyError, TypeError, ValueError, AttributeError, IndexError) as e:
        erros.append(f"estrutura inválida ({type(e).__name__}: {e})")
    return erros, pendencias, rel


def _validar(P, S, PARAM, pre_selo, checar_travas, ok, erros, pendencias, rel):
    ok(isinstance(P.get("versao"), str) and re.fullmatch(r"\d+\.\d+\.\d+", P.get("versao", "")), "versao ausente ou fora do formato X.Y.Z")
    ok("selado com /selar" in P.get("_sobre", {}).get("nota", ""), "_sobre.nota não diz que o arquivo é selado com /selar antes da coleta")
    # toda chave de topo sem '_' vale como regra: ou é a versão ou é um bloco (objeto), que a trava de CHAVES_REF vê
    for k, v in P.items():
        if not str(k).startswith("_") and k != "versao":
            ok(isinstance(v, dict), f"chave de topo {k!r} não é bloco (objeto): todo campo sem '_' fica dentro de um bloco "
                                    "com _fonte e _status, para a trava o ver")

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
        for k in sorted(set(trav) | set(TRAVAS_TEXTO)):
            if k not in TRAVAS_TEXTO:
                erros.append(f"trava de texto: {k} não tem trava no validador (campo novo)")
            elif k not in trav:
                erros.append(f"trava de texto: {k} sumiu do arquivo ou passou para SO_NO_DIA")
            elif TRAVAS_TEXTO[k] != trav[k]:
                erros.append(f"trava de texto: {k} mudou (status {efetivo.get(tuple(k.split('.', 1)))}; esperado {TRAVAS_TEXTO[k][:16]}..., "
                             f"obtido {trav[k][:16]}...); mudar exige --imprimir-travas --motivo")
        for k, s_ in stat.items():
            if STATUS_REF.get(k) != s_:
                erros.append(f"status: {k} = {s_}, referência = {STATUS_REF.get(k)} (mudança de status exige atualizar o validador)")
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
    ok(r["ordem_V_TS"].endswith("para j = 1 .. M-1"), "ordem_V_TS: todos os deslocamentos j = 1 .. M-1 (PM §3.6)")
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
    cl = al["convencao_lsb"]
    for frase, msg in (
            ("calcula antes o número da rodada esperada, R_esperado", "o programa calcula o número da rodada esperada antes de buscar"),
            ("busca a resposta por esse número (/public/{R_esperado}, nunca /public/latest)", "busca pelo número, nunca /public/latest"),
            ("verifica a assinatura BLS contra trava_de_tempo.chave_publica (a chave fixada, nunca buscada na rede) sobre a mensagem derivada de R_esperado",
             "a assinatura é verificada sobre a mensagem de R_esperado, com a chave fixada"),
            ("o campo round da resposta nunca entra na verificação nem em conta nenhuma", "o campo round da resposta nunca entra na verificação"),
            ("resposta com round diferente de R_esperado é inválida", "round diferente de R_esperado invalida a resposta"),
            ("sem trocar de número", "no lacre, sem resposta válida, busca de novo a mesma rodada"),
            ("R_esperado = R* = R0 do registro de lacre + deslocamento_R_estrela", "no alvo, R_esperado = R0 do lacre + deslocamento"),
            ("randomness = SHA-256(assinatura), recalculado localmente depois da verificação", "randomness recalculado da assinatura"),
            ("o campo randomness vindo do relay nunca é usado direto", "o randomness do relay nunca é usado direto"),
            ("se ele divergir do recalculado, a resposta da rodada é inválida", "divergência invalida a resposta da rodada"),
            ("int(randomness_recalculado_hex, 16) & 1", "LSB = int(randomness_recalculado_hex, 16) & 1")):
        ok(frase in cl, f"alvo.convencao_lsb: {msg} (falta: '{frase}')")
    ok(cl.count("round") == 2, "alvo.convencao_lsb: o campo round da resposta só pode aparecer para dizer que nunca entra na conta e que "
                               "round diferente de R_esperado invalida a resposta")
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

    # rodada 4: prova do horário do selo (método da T-149, não valor do dia)
    ph = P["rodada_alvo"]["prova_do_horario_do_selo"]
    ok(isinstance(ph, dict) and "metodo" in ph and "antes de horario(R*)" in ph.get("o_que_precisa_provar", "")
       and "sem confiar no operador" in ph.get("o_que_precisa_provar", "")
       and isinstance(ph.get("criterio_aceite"), list) and len(ph["criterio_aceite"]) >= 3,
       "rodada_alvo.prova_do_horario_do_selo: método (T-149), o que precisa provar (selo antes de horario(R*), sem confiar no operador) e critério de aceite")
    crits = ph.get("criterio_aceite") if isinstance(ph, dict) else None
    ra0, fp0, tr0 = P["rodada_alvo"], P["falha_tlock_prazo"], P["trava_de_tempo"]
    prec = ra0["deslocamento_R_estrela"] * tr0["periodo_s"] - ra0["max_idade_R0_s"] - fp0["prazo_cifragem_fim_ciclo_s"]
    ok(prec > 0, f"rodada_alvo.prova_do_horario_do_selo: precisão exigida do carimbo = {prec:g} s, não positiva")
    # rodada 6: os 5 itens, cada um na sua posição, com as frases que fazem dele um critério
    itens_ph = [
        ("precisão do carimbo", ["precisão documentada em fonte citada", "fica abaixo de deslocamento_R_estrela * periodo_s - max_idade_R0_s - prazo_cifragem_fim_ciclo_s",
                                 f"({prec:g} s com os valores atuais)", "ou deslocamento_R_estrela aumenta até isso valer"]),
        ("verificável por terceiro", ["verificável por terceiro com ferramenta pública", "sem chave nem servidor sob controle do projeto",
                                      "fica escrita no pré-registro"]),
        ("atraso forçado", ["o teste com atraso forçado da T-058 tira do placar todos os ciclos selados tarde e nenhum selado no prazo"]),
        ("rejeição automática conferida", ["a regra rodada_alvo.rejeicao_automatica é conferida na abertura com esse carimbo",
                                           "por script que não importa o analisador"]),
        ("parecer do auditor", ["parecer do auditor-de-sinal sobre o método antes de ele passar a decidido"]),
    ]
    if ok(isinstance(crits, list) and len(crits) == len(itens_ph) and all(isinstance(c, str) for c in crits),
          f"rodada_alvo.prova_do_horario_do_selo.criterio_aceite: tem de ter exatamente {len(itens_ph)} itens de texto"):
        for n_it, ((nome_it, frases), c) in enumerate(zip(itens_ph, crits), 1):
            faltam = [f for f in frases if f not in c]
            ok(not faltam, f"rodada_alvo.prova_do_horario_do_selo.criterio_aceite[{n_it - 1}] ({nome_it}) sem: {faltam}")
    if status_efetivo(P).get(("rodada_alvo", "prova_do_horario_do_selo")) == "decidido":
        ok(isinstance(ph.get("metodo"), str) and ph["metodo"].strip(), "rodada_alvo.prova_do_horario_do_selo decidida sem metodo")

    # rodada 4: regra do slot e tetos de perda
    rs = P["calendario_datas"]["regra_slot"]
    ok("o ciclo do slot k é o primeiro lacre com hora em [t_k, t_k + tolerancia_lacre_s]" in rs
       and "nenhum lacre posterior o substitui" in rs,
       "calendario_datas.regra_slot: o ciclo do slot é o PRIMEIRO lacre da janela, e nenhum lacre posterior o substitui")
    ok("um segundo lacre no mesmo slot" in rs and "não entra no primário, no T, na V_SIL nem nas secundárias, e conta como desvio" in rs
       and "o slot sem ciclo válido é perda" in rs,
       "calendario_datas.regra_slot: segundo lacre no slot fora de tudo e contado como desvio; slot sem ciclo é perda")
    tp_ = P["tetos_perdas"]
    ok("por qualquer causa" in tp_["perda"] and tp_["perda"].startswith("todo ciclo do calendário que não vira ciclo válido"),
       "tetos_perdas.perda: todo ciclo do calendário que não vira ciclo válido, por qualquer causa")
    ok(tp_["desvio"].startswith("qualquer outra perda") and "rede local fora" in tp_["desvio"] and "falha da cifragem" in tp_["desvio"],
       "tetos_perdas.desvio: qualquer outra perda, inclusive rede local fora e falha da cifragem")
    ok("sem registro de sorteio" in tp_["lacre_sem_sorteio"] and "sem registro de falha da cifragem" in tp_["lacre_sem_sorteio"]
       and "conta como desvio, não aqui" in tp_["lacre_sem_sorteio"],
       "tetos_perdas.lacre_sem_sorteio: lacre sem registro de sorteio nem de falha; a falha registrada conta como desvio")
    ok(tp_["regra_contagem"].startswith("teto = floor(fração * ciclos_calendario)") and "sem decifrar nada" in tp_["regra_contagem"],
       "tetos_perdas.regra_contagem: floor(fração * ciclos_calendario), contagem sem decifrar nada")
    ok("qualquer braço" in tp_["unidade"] and "ciclo do calendário" in tp_["unidade"], "tetos_perdas.unidade: ciclo do calendário, qualquer braço")
    cs = r["conjunto_S_V_rand_V_TS"]
    ok("(selo anterior a horario(R*), assinatura drand verificada, health tests aprovados) e não injetados; M = número desses ciclos" in cs
       and cs.endswith("M = número desses ciclos"),
       "conjunto_S_V_rand_V_TS: lista fechada de regras prévias (selo antes de R*, assinatura, health tests) e não injetados")

    # rodada 4: palavras de exceção ou exclusão nos campos que fecham portas de fabricação de sinal.
    # Rodada 6: SÓ AVISO (não pega sinônimos); quem reprova qualquer mudança de redação é TRAVAS_TEXTO.
    for caminho, (permitidas, fechado) in list(GUARDADOS.items()) + [(k, (v, False)) for k, v in GUARDADOS_NUCLEO.items()]:
        bl, campo = caminho.split(".")
        v = P.get(bl, {}).get(campo)
        if isinstance(v, str):
            achadas = clausulas_banidas(v, permitidas, fechado, extra=caminho in GUARDADOS)
            if achadas:
                rel["avisos"].append(f"{caminho}: palavra de exceção ou exclusão fora da redação aprovada ({', '.join(achadas[:4])})")

    # rodada 6: reconferência da autocorrelação na coleta (proposta): conjunto, estimador e tetos recalculados
    acc = pv["autocorrelacao_coleta"]
    for frase in ("antes do Z", "todos os ciclos válidos de fonte física (PEDIDO, inclusive os marcados, PERGUNTA e SILENCIO; PRNG fora)",
                  "válidos pelas mesmas regras prévias do primário e sem nenhuma exclusão pelo valor de d", "para cada h = 1 .. 10",
                  "d_bar = média de d no conjunto", "o mesmo estimador da calibração", "R^2 de previsão dos lags 1 a 10 por Levinson-Durbin",
                  "reprova se algum rho_hat(h) de h = 1 .. 10 > autocorrelacao_coleta_limites.teto_rho",
                  "ou se R2_hat > autocorrelacao_coleta_limites.teto_r2", "a F1 é Inválido (artefato)"):
        ok(frase in acc, f"portao_validade.autocorrelacao_coleta sem '{frase}' (conjunto de fonte física, estimador da calibração, "
                         "lags 1 a 10 e R^2 contra os tetos calculados, antes do Z; se reprovar, Inválido (artefato))")
    lim = pv["autocorrelacao_coleta_limites"]
    K_cal = P["ciclo"]["ciclos_por_dia"]
    cal_ = P["calibracao"]
    ok(eh_num(lim["alfa_falso_alarme"]) and 0 < lim["alfa_falso_alarme"] <= 0.01,
       "autocorrelacao_coleta_limites.alfa_falso_alarme fora de (0, 0,01]: o requisito é <= 1% de reprovar uma fonte que passou na calibração")
    ok(lim["n_testes"] == 11, "autocorrelacao_coleta_limites.n_testes != 11 (10 lags + R^2; Bonferroni)")
    ok(eh_num(lim["fator_memoria"]) and lim["fator_memoria"] >= 2.0,
       "autocorrelacao_coleta_limites.fator_memoria < 2 (criterios_calibracao.saida.txt, seção 4: com memória de ~100 min o dp do R2_hat é ~2x o da aproximação delta)")
    rho_cal_max = cal_["rho_lag1_ic_sup_max"] - Z975_IC / math.sqrt(K_cal - 1)
    pares_min = math.floor((P["calendario"]["ciclos_calendario"] - 10)
                           * ((1 - P["bracos"]["fracao_prng"]) * (1 - P["tetos_perdas"]["fracao_teto_perdas"])) ** 2)
    z_col = inv_sf(lim["alfa_falso_alarme"] / lim["n_testes"]) if eh_num(lim["alfa_falso_alarme"]) and lim["alfa_falso_alarme"] > 0 else float("nan")
    r2m = cal_["r2_previsao_lags_1_10_max"]
    t_rho = rho_cal_max + z_col / math.sqrt(pares_min)
    t_r2 = r2m + 10 / pares_min + z_col * lim["fator_memoria"] * 2 * math.sqrt(r2m) / math.sqrt(pares_min)
    for campo, esperado, casas in (("rho_cal_max", rho_cal_max, 4), ("pares_min", pares_min, None), ("z_coleta", z_col, 4),
                                   ("teto_rho", t_rho, 4), ("teto_r2", t_r2, 4)):
        e_ = esperado if casas is None else round(esperado, casas)
        ok(eh_num(lim[campo]) and abs(lim[campo] - e_) < 1e-12,
           f"autocorrelacao_coleta_limites.{campo} = {lim[campo]}, a regra dá {e_} (o validador recalcula)")
    dp02 = math.sqrt(1 - 0.04) / math.sqrt(pares_min)
    poder02 = sf((lim["teto_rho"] - 0.2) / dp02) if eh_num(lim["teto_rho"]) else 0.0
    ok(eh_num(lim["teto_rho"]) and lim["teto_rho"] < cal_["rho_lag1_ic_sup_max"] and poder02 >= 0.95,
       f"autocorrelacao_coleta_limites.teto_rho: uma deriva para rho = 0,2 tem de reprovar com chance >= 0,95 (aprox. normal: {poder02:.3f})")
    rel.update(acc_poder02=poder02, acc_lim=lim, acc_rho_cal_max=rho_cal_max)
    st_acc = status_efetivo(P)
    menciona = any("autocorrelação na coleta" in it for it in itens)
    artefato = pv["resultado_se_falhar"].split("Inválido (desvio)")[0]
    if st_acc.get(("portao_validade", "autocorrelacao_coleta")) == "decidido":
        ok(st_acc.get(("portao_validade", "autocorrelacao_coleta_limites")) == "decidido",
           "portao_validade.autocorrelacao_coleta decidido com os limites ainda não decididos")
        ok(menciona, "portao_validade.autocorrelacao_coleta decidido sem um item em portao_validade.itens que a cite "
                     "('autocorrelação na coleta'): seria letra morta")
        ok("autocorrelação na coleta" in artefato, "portao_validade.autocorrelacao_coleta decidido sem a menção em resultado_se_falhar "
                                                   "como Inválido (artefato): seria letra morta")
    else:
        ok(not menciona and "autocorrelação na coleta" not in pv["resultado_se_falhar"],
           "portao_validade.itens ou resultado_se_falhar citam a autocorrelação na coleta, mas o critério não está decidido")

    # rodada 4: limiar da League (só texto da garantia; não afirma o t atual sem fonte)
    ll = P["trava_de_tempo"]["limiar_league"]
    if ll.get("t_atual") is not None:
        ok(eh_int(ll["t_atual"]) and 0 < ll["t_atual"] <= ll["group_size_info_atual"] and "não achado" not in ll.get("t_atual_fonte", ""),
           "trava_de_tempo.limiar_league.t_atual preenchido sem fonte ou fora de (0, group_size]")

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
        p_lb = ac.get("p_ljung_box_ar1") if isinstance(ac, dict) else None
        bom = bom and eh_num(p_lb) and 0 <= p_lb <= 1
        if ok(bom, "calibracao.autocorrelacao_d_entre_ciclos fora do formato (K, rho e ic_sup com 10 lags, "
                   "p_ljung_box_ar1 em [0, 1])"):
            ok(ac["K"] == c["ciclos_por_dia"], f"autocorrelacao: K = {ac['K']}; tem de ser exatamente {c['ciclos_por_dia']} "
                                               "(os 1.440 primeiros ciclos consecutivos; os tetos da coleta são calculados com esse K)")
            ok(all(-1 <= x <= 1 for x in ac["rho"]), "autocorrelacao: rho fora de [-1, 1]")
            # rodada 6: o IC é recalculado a partir de rho e K (método da seção 3 de criterios_calibracao.py, com 1,96)
            ic_calc = [ac["rho"][h - 1] + Z975_IC / math.sqrt(ac["K"] - h) if ac["K"] - h > 0 else float("inf") for h in range(1, 11)]
            curtos = [h for h in range(1, 11) if ac["ic_sup"][h - 1] < ic_calc[h - 1] - 1e-9]
            ok(not curtos, "autocorrelacao: ic_sup informado menor que o recalculado rho + 1,96 / sqrt(K - h) nos lags "
                           f"{curtos} (recalculado: {[round(ic_calc[h - 1], 4) for h in curtos]}): um IC estreito deixa passar uma fonte perto do teto")
            ic_ef = [max(a_, b_) for a_, b_ in zip(ac["ic_sup"], ic_calc)]  # os tetos usam o maior dos dois
            ok(cal_b["rho_lag1_ic_sup"] == ac["ic_sup"][0], "rho_lag1_ic_sup != autocorrelacao_d_entre_ciclos.ic_sup[0]")
            ok(ic_ef[0] <= rmax, f"autocorrelacao: IC sup do lag 1 (recalculado) = {ic_ef[0]:.4f} > {rmax}: o microfone reprova")
            ok(max(ic_ef[1:]) <= rmax_l, f"autocorrelacao: IC sup de algum lag de 2 a 10 (recalculado) > {rmax_l}: o microfone reprova")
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
            ok(eh_int(iv["k_inj"]) and iv["k_inj"] == k_esp, f"injecao_valores.k_inj != round(200 sqrt(max(1, {kh}))) = {k_esp} (inteiro)")
            ok(iv["eps_inj"] is not None and abs(iv["eps_inj"] - inj["eps_injecao"] * math.sqrt(max(1.0, kh))) < 1e-12, "injecao_valores.eps_inj fora da fórmula")
    else:
        ok(iv["k_inj"] is None and iv["eps_inj"] is None, "k_inj ou eps_inj preenchidos sem kappa_hat")
    rho = cal_b["rho_lag1_ic_sup"]
    if rho is not None:
        ok(eh_num(rho) and rho <= rmax, f"calibracao.rho_lag1_ic_sup = {rho} > {rmax}: o microfone reprova (PM §3.6, §3.10)")
    kappas = [0.8, 1.0, 1.3, 2.0, 4.0, kmax] + ([kh] if eh_num(kh) and kh > 0 else [])
    for kk in kappas:  # o injetado fica abaixo de meio desvio padrão de d (PM §7.1 item 5)
        ok(round(200 * math.sqrt(max(1.0, kk))) < 0.5 * math.sqrt(max(1.0, kk) * n / 4), f"k_inj >= meio desvio padrão de d com kappa {kk}")

    # hashes do dia, quando preenchidos
    for caminho in ("banco_chamadas.sha256_banco",):
        bl, campo = caminho.split(".")
        v = P[bl][campo]
        if v is not None:
            ok(eh_hex(v, 64), f"{caminho} tem de ser SHA-256 em hex minúsculo de 64 caracteres")

    # rodada 6: chamadas fixas do simulador e do analisador; arquivos relativos dentro do repositório e hash conferido no disco
    xc = P["exame_de_admissao_comandos"]
    contratos = {"simulador": "lista fixa [sys.executable, \"-I\", arquivo_simulador, semente, eps, saida, cenario, modelo, kappa, rho, n_ciclos, n_bits]",
                 "analisador": "lista fixa [sys.executable, \"-I\", arquivo_analisador, parametros, assinatura, dados, saida_json]"}
    for prog, contrato in contratos.items():
        ca = xc[f"chamada_{prog}"]
        ok(isinstance(ca, str) and contrato in ca and "subprocess sem shell" in ca
           and "nenhum outro argumento, opção ou variável de ambiente" in ca,
           f"exame_de_admissao_comandos.chamada_{prog}: {contrato}, sem shell e sem argumento livre")
        ok(f"comando_{prog}" not in xc and f"marcadores_{prog}" not in xc,
           f"exame_de_admissao_comandos: comando_{prog} (modelo de comando livre) não pode voltar; a chamada é fixa")
        aa, sa = xc[f"arquivo_{prog}"], xc[f"sha256_{prog}"]
        ok(aa is None or isinstance(aa, str), f"exame_de_admissao_comandos.arquivo_{prog} tem de ser texto (string)")
        ok(sa is None or eh_hex(sa, 64), f"exame_de_admissao_comandos.sha256_{prog} tem de ser SHA-256 em hex minúsculo de 64 caracteres")
        if isinstance(aa, str):
            pp = PurePosixPath(aa)
            bom_aa = (aa == aa.strip() and aa and not pp.is_absolute() and not aa.startswith("~") and "\\" not in aa
                      and ".." not in pp.parts and pp.suffix == ".py" and (RAIZ / aa).resolve().is_relative_to(RAIZ.resolve()))
            if ok(bom_aa, f"exame_de_admissao_comandos.arquivo_{prog} = {aa!r}: tem de ser caminho relativo à raiz do repositório, "
                          "sem '..', dentro dele e terminado em .py"):
                alvo_aa = RAIZ / aa
                if alvo_aa.is_file():
                    h_aa = hashlib.sha256(alvo_aa.read_bytes()).hexdigest()
                    rel[f"sha256_{prog}_disco"] = h_aa
                    ok(sa == h_aa, f"exame_de_admissao_comandos.sha256_{prog} != SHA-256 de {aa} no disco ({h_aa[:16]}...)")
                elif pre_selo:
                    erros.append(f"pré-selo: exame_de_admissao_comandos.arquivo_{prog} {aa} não existe no repositório")
        elif sa is not None:
            erros.append(f"sha256_{prog} preenchido sem arquivo_{prog}")
    ca = xc["chamada_analisador"]
    ok(isinstance(ca, str) and "\"rejeita_nulo\" (booleano" in ca and "\"zona\"" in ca and "ambiente mínimo (só PATH e LANG)" in ca,
       "exame_de_admissao_comandos.chamada_analisador: a saida_json tem de trazer \"rejeita_nulo\" (booleano) e \"zona\", "
       "e o analisador roda com ambiente mínimo (só PATH e LANG)")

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
    ini = cd["inicio_coleta_unix"]
    if ini is not None:
        ok(eh_int(ini) and INICIO_MIN_UNIX <= ini < INICIO_MAX_UNIX,
           f"calendario_datas.inicio_coleta_unix = {ini}: tem de ser inteiro (segundos Unix, UTC) em [{INICIO_MIN_UNIX}, {INICIO_MAX_UNIX}) (2026-12-01 a 2027)")
        ok(cd["fim_coleta_unix"] == ini + cal["dias_coleta"] * 86400, "fim_coleta_unix != inicio + dias * 86400")
    elif cd["fim_coleta_unix"] is not None:
        erros.append("fim_coleta_unix preenchido sem inicio_coleta_unix")
    if cd["fim_coleta_unix"] is not None:
        alvo_t = cd["fim_coleta_unix"] + ots["f_ots_s"]
        r_fim = math.ceil((alvo_t - tr["genese_unix"]) / tr["periodo_s"]) + 1
        ok(eh_int(tr["rodada_liberacao"]) and tr["rodada_liberacao"] == r_fim,
           f"rodada_liberacao != {r_fim} (primeira rodada com horário >= fim + F_ots, horario(r) = genese_unix + (r - 1) * periodo_s)")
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
    # rodada 4: o comentário de cada linha do PARAM cita o caminho e o status no arquivo; os dois têm de bater
    try:
        coment = ler_comentarios_param()
    except OSError:
        coment = {}
    st_ef = status_efetivo(P)
    for chave in PARAM:
        if chave in PARAM_SO_SCRIPT or chave not in MAPA_PARAM:
            continue
        c = coment.get(chave)
        bl, campo = MAPA_PARAM[chave].split(".")
        ok(c is not None and c[0] == MAPA_PARAM[chave] and c[1] == st_ef.get((bl, campo)),
           f"comentário do PARAM em regra_decisao_f1.py: {chave} cita {c}, o arquivo tem {MAPA_PARAM[chave]} ({st_ef.get((bl, campo))})")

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


def _datas(inicio, delta_r=0, delta_fim=0):
    """Preenche inicio, fim e R_fim pelas fórmulas do arquivo; os deltas estragam um deles."""
    def f(P):
        cd, tr = P["calendario_datas"], P["trava_de_tempo"]
        fim = inicio + P["calendario"]["dias_coleta"] * 86400
        cd["inicio_coleta_unix"], cd["fim_coleta_unix"] = inicio, fim + delta_fim
        r = math.ceil((fim + P["ots"]["f_ots_s"] - tr["genese_unix"]) / tr["periodo_s"]) + 1
        tr["rodada_liberacao"] = (int(r) if r == int(r) else r) + delta_r
    return f


def _autoc(rho, K=1440, meia=0.052, ic_sup=None, p_lb=0.4, tirar=()):
    """Preenche a autocorrelação da calibração; ic_sup = rho + meia (>= 1,96 / sqrt(K - h) com K = 1440)."""
    def f(P):
        ics = [round(r + meia, 6) for r in rho] if ic_sup is None else ic_sup
        ac = {"K": K, "rho": rho, "ic_sup": ics, "p_ljung_box_ar1": p_lb}
        for k in tirar:
            ac.pop(k)
        P["calibracao"]["autocorrelacao_d_entre_ciclos"] = ac
        P["calibracao"]["rho_lag1_ic_sup"] = ics[0]
    return f


def _kappa(kh, k_inj=None):
    def f(P):
        P["calibracao"]["kappa_hat"] = kh
        P["injecao_valores"]["k_inj"] = round(200 * math.sqrt(max(1.0, kh))) if k_inj is None else k_inj
        P["injecao_valores"]["eps_inj"] = P["injecao"]["eps_injecao"] * math.sqrt(max(1.0, kh))
    return f


ARQ_EXEMPLO_ANALISADOR = Path(__file__).resolve().relative_to(RAIZ).as_posix()  # o próprio validador: existe sempre, só para os testes


def _programa(prog, caminho, sha=None):
    """Preenche arquivo_<prog> e sha256_<prog>; sem sha, usa o SHA-256 do arquivo no disco."""
    def f(P):
        xc = P["exame_de_admissao_comandos"]
        xc[f"arquivo_{prog}"] = caminho
        xc[f"sha256_{prog}"] = sha if sha is not None else hashlib.sha256((RAIZ / caminho).read_bytes()).hexdigest()
    return f


def _analisador(caminho, sha=None):
    return _programa("analisador", caminho, sha)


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
    ("chave de topo nova que não é bloco", _set("exclusoes", "ciclos com |d| > 5 sigma saem")),
    ("chave de topo nova numérica", _set("alfa", 0.05)),
    ("bloco trocado por texto", _set("abertura", "duas aberturas permitidas")),
    ("regra de cálculo como definido_no_selo", _set("calibracao._status_por_campo.regra_kappa_hat", "definido_no_selo")),
    ("conjunto_V_SIL com |d| < 3 sigma", _set("regra_decisao.conjunto_V_SIL", "ciclos SILENCIO válidos com |d| < 3σ; V_SIL = M * (média de d^2 nesses ciclos)")),
    ("ordem_V_TS aleatória", _set("regra_decisao.ordem_V_TS", "os M ciclos de S em ordem aleatória; S_j = soma sobre i de s_((i + j) mod M) * d_i")),
    ("conjunto de S com os injetados", _set("regra_decisao.conjunto_S_V_rand_V_TS", "os mesmos M ciclos para S, V_rand e V_TS: PEDIDO e PERGUNTA de fonte física válidos, inclusive injetados")),
    ("kappa_max 50", _set("calibracao.kappa_max", 50.0)),
    ("rho_lag1_ic_sup_max 0,95", _set("calibracao.rho_lag1_ic_sup_max", 0.95)),
    ("lags 2 a 10 com teto 0,6", _set("calibracao.rho_lags_2_10_ic_sup_max", 0.6)),
    ("R^2 de previsão com teto 0,5", _set("calibracao.r2_previsao_lags_1_10_max", 0.5)),
    ("lag 3 com IC sup 0,5 na medida", _autoc([0.05, 0.0, 0.45] + [0.0] * 7)),
    ("memória longa: 0,12 em todos os lags", _autoc([0.12] * 10)),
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
    # rodada 4 da revisão do arquivo
    ("LSB pelo randomness do relay", _set("alvo.convencao_lsb", "LSB = int(randomness_hex, 16) & 1, ou seja, o bit menos significativo do último byte do valor de 32 bytes da rodada, com a assinatura BLS verificada")),
    ("LSB aceita o relay quando diverge", _set("alvo.convencao_lsb", lambda v: v.replace("a resposta da rodada é inválida", "vale o valor do relay"))),
    ("LSB com a chave pública buscada no relay", _set("alvo.convencao_lsb", lambda v: v.replace("contra trava_de_tempo.chave_publica (a chave fixada, nunca buscada na rede)", "contra a chave pública do /info do relay"))),
    ("LSB com exceção no fim", _set("alvo.convencao_lsb", lambda v: v + ", salvo quando o relay estiver lento, em que vale o randomness do relay")),
    ("prova do horário volta a definido_no_selo", _set("rodada_alvo._status_por_campo.prova_do_horario_do_selo", "definido_no_selo")),
    ("prova do horário sem critério de aceite", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite", [])),
    ("prova do horário sem 'antes de horario(R*)'", _set("rodada_alvo.prova_do_horario_do_selo.o_que_precisa_provar", "que cada selo foi carimbado")),
    ("slot: último lacre", _set("calendario_datas.regra_slot", lambda v: v.replace("é o primeiro lacre com hora", "é o último lacre com hora"))),
    ("slot: lacre posterior substitui o anterior", _set("calendario_datas.regra_slot", lambda v: v.replace("nenhum lacre posterior o substitui", "um lacre posterior no mesmo slot o substitui se o primeiro for abandonado"))),
    ("slot: segundo lacre entra no primário", _set("calendario_datas.regra_slot", lambda v: v.replace("um segundo lacre no mesmo slot ou ", ""))),
    ("slot: o anterior pode ser descartado", _set("calendario_datas.regra_slot", lambda v: v + "; o operador pode descartar o lacre anterior do mesmo slot")),
    ("slot com exceção no fim", _set("calendario_datas.regra_slot", lambda v: v + ", salvo quando o daemon reiniciar")),
    ("perda só com causa registrada", _set("tetos_perdas.perda", lambda v: v.replace("por qualquer causa", "por causa registrada"))),
    ("perda com exceção no fim", _set("tetos_perdas.perda", lambda v: v + ", exceto quedas de energia")),
    ("lacuna inclui a rede local fora", _set("tetos_perdas.lacuna", lambda v: v.replace("health test reprovado", "health test reprovado, rede local fora"))),
    ("lacuna inclui a falha da cifragem", _set("tetos_perdas.lacuna", lambda v: v + ", falha da cifragem tlock")),
    ("desvio sem a rede local", _set("tetos_perdas.desvio", lambda v: v.replace("rede local fora e ", ""))),
    ("desvio com exceção no fim", _set("tetos_perdas.desvio", lambda v: v + ", menos as falhas da cifragem")),
    ("lacre sem sorteio conta como lacuna", _set("tetos_perdas.lacre_sem_sorteio", lambda v: v.replace("conta como desvio, não aqui", "conta como lacuna"))),
    ("lacre sem sorteio com exceção no fim", _set("tetos_perdas.lacre_sem_sorteio", lambda v: v + "; não conta se o daemon reiniciou")),
    ("contagem com exceção no fim", _set("tetos_perdas.regra_contagem", lambda v: v + "; os ciclos do primeiro dia não contam")),
    ("V_SIL exceto |d| > 3 sigma", _set("regra_decisao.conjunto_V_SIL", lambda v: v + ", exceto os ciclos com |d| > 3σ")),
    ("V_SIL sem os d^2 altos, sem palavra de exceção", _set("regra_decisao.conjunto_V_SIL", lambda v: v + "; os ciclos com d^2 acima de 9 n/4 ficam de fora")),
    ("V_SIL sem os outliers", _set("regra_decisao.conjunto_V_SIL", lambda v: v + " (outliers à parte)")),
    ("ordem da V_TS com exceção", _set("regra_decisao.ordem_V_TS", lambda v: v + ", salvo os ciclos depois de uma lacuna, que vão para o fim")),
    ("conjunto de S com exclusão no fim", _set("regra_decisao.conjunto_S_V_rand_V_TS", lambda v: v + "; excluídos os ciclos atípicos")),
    ("conjunto de S com regra prévia nova", _set("regra_decisao.conjunto_S_V_rand_V_TS", lambda v: v.replace("health tests aprovados)", "health tests aprovados, kappa local abaixo de 2)"))),
    ("T menos os perdidos por queda de energia", _set("portao_validade.estatistica_T", lambda v: v + ", menos os ciclos perdidos por queda de energia")),
    ("T só quando houver mais de 10 perdidos", _set("portao_validade.estatistica_T", lambda v: v + "; só se calcula quando houver mais de 10 perdidos")),
    ("autocorrelação na coleta só nos lags 1 a 3", _set("portao_validade.autocorrelacao_coleta", lambda v: v.replace("h = 1 .. 10", "h = 1 .. 3"))),
    ("autocorrelação na coleta só gera aviso", _set("portao_validade.autocorrelacao_coleta", lambda v: v.replace("Inválido (artefato)", "aviso no relatório"))),
    ("autocorrelação na coleta com teto 0,5", _set("portao_validade.autocorrelacao_coleta", lambda v: v.replace("autocorrelacao_coleta_limites.teto_rho", "0,5"))),
    ("autocorrelação na coleta com exceção", _set("portao_validade.autocorrelacao_coleta", lambda v: v + ", exceto se a deriva for atribuída ao ambiente")),
    ("início da coleta em 2025", _datas(1735689600)),
    ("início da coleta em 2030", _datas(1893456000)),
    ("início da coleta em milissegundos", _datas(1800000000000)),
    ("início da coleta fracionário", _datas(1800000000.5)),
    ("rodada de liberação uma antes", _datas(1800000000, delta_r=-1)),
    ("fim da coleta um dia antes", _datas(1800000000, delta_fim=-86400)),
    ("sha256_banco em maiúsculas", _set("banco_chamadas.sha256_banco", "AB" * 32)),
    ("sha256_banco com 63 hex", _set("banco_chamadas.sha256_banco", "a" * 63)),
    ("sha256_analisador não hex", _set("exame_de_admissao_comandos.sha256_analisador", "g" * 64)),
    ("k_inj fora da fórmula com kappa 1,3", _kappa(1.3, k_inj=229)),
    ("k_inj não inteiro com kappa 1,3", _kappa(1.3, k_inj=228.0)),
    # rodada 4, segunda parte (fecha as ressalvas da revisão 3)
    ("autocorrelação: K 1440, rho_1 0,19 e ic_sup_1 0,195 (IC estreito)", _autoc([0.19] + [0.0] * 9, ic_sup=[0.195] + [0.052] * 9)),
    ("autocorrelação: K 12 com ic_sup_1 0,19", _autoc([0.0] * 10, K=12, ic_sup=[0.19] + [0.6] * 9)),
    ("autocorrelação sem p_ljung_box_ar1", _autoc([0.02] * 10, tirar=("p_ljung_box_ar1",))),
    ("autocorrelação com p_ljung_box_ar1 1,5", _autoc([0.02] * 10, p_lb=1.5)),
    ("prova do horário só com os critérios 2 a 4", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite", lambda v: v[1:4])),
    ("prova do horário com precisão de 30 s", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite",
                                                   lambda v: [x.replace("(15 s com", "(30 s com") for x in v])),
    ("prova do horário sem o parecer do auditor", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite", lambda v: v[:-1])),
    ("LSB sem amarrar a rodada R*", _set("alvo.convencao_lsb", lambda v: v.replace(", e resposta com round diferente de R_esperado é inválida", ""))),
    ("LSB pela rodada do campo round", _set("alvo.convencao_lsb", lambda v: v.replace(
        "sobre a mensagem derivada de R_esperado", "sobre a mensagem derivada do campo round da resposta"))),
    ("LSB por /public/latest", _set("alvo.convencao_lsb", lambda v: v.replace("(/public/{R_esperado}, nunca /public/latest)", "(/public/latest)"))),
    ("ordem da V_TS com j = 1 .. 100", _set("regra_decisao.ordem_V_TS", lambda v: v.replace("j = 1 .. M-1", "j = 1 .. 100"))),
    ("autocorrelação na coleta decidida sem entrar no portão", _set("portao_validade._status_por_campo.autocorrelacao_coleta", "decidido")),
    # rodada 6 da revisão do arquivo
    ("autocorrelação: K 2880 (dois dias)", _autoc([0.02] * 10, K=2880)),
    ("autocorrelação: ic_sup do lag 5 mais estreito que o recalculado", _autoc([0.02] * 10, ic_sup=[0.072] * 4 + [0.06] + [0.072] * 5)),
    ("autocorrelação: rho fora de [-1, 1]", _autoc([1.5] + [0.0] * 9)),
    ("coleta: teto_rho 0,25", _set("portao_validade.autocorrelacao_coleta_limites.teto_rho", 0.25)),
    ("coleta: teto_r2 0,2", _set("portao_validade.autocorrelacao_coleta_limites.teto_r2", 0.2)),
    ("coleta: fator_memoria 1", _set("portao_validade.autocorrelacao_coleta_limites.fator_memoria", 1.0)),
    ("coleta: n_testes 1", _set("portao_validade.autocorrelacao_coleta_limites.n_testes", 1)),
    ("coleta: alfa 0,05", _set("portao_validade.autocorrelacao_coleta_limites.alfa_falso_alarme", 0.05)),
    ("coleta: pares_min 20000", _set("portao_validade.autocorrelacao_coleta_limites.pares_min", 20000)),
    ("coleta: só nos SILENCIO", _set("portao_validade.autocorrelacao_coleta", lambda v: v.replace(
        "todos os ciclos válidos de fonte física (PEDIDO, inclusive os marcados, PERGUNTA e SILENCIO; PRNG fora)", "todos os ciclos SILENCIO válidos"))),
    ("coleta: sem centrar", _set("portao_validade.autocorrelacao_coleta", lambda v: v.replace("com d_bar = média de d no conjunto, ", ""))),
    ("coleta: sem o R^2", _set("portao_validade.autocorrelacao_coleta", lambda v: v.replace(" ou se R2_hat > autocorrelacao_coleta_limites.teto_r2", ""))),
    ("coleta citada em itens sem estar decidida", _set("portao_validade.itens", lambda v: v + ["autocorrelação na coleta dentro dos tetos"])),
    ("coleta decidida, em itens, sem resultado_se_falhar", _seq(
        _set("portao_validade._status_por_campo.autocorrelacao_coleta", "decidido"),
        _set("portao_validade._status_por_campo.autocorrelacao_coleta_limites", "decidido"),
        _set("portao_validade.itens", lambda v: v + ["autocorrelação na coleta dentro dos tetos"]))),
    ("coleta decidida sem os limites decididos", _seq(
        _set("portao_validade._status_por_campo.autocorrelacao_coleta", "decidido"),
        _set("portao_validade.itens", lambda v: v + ["autocorrelação na coleta dentro dos tetos"]),
        _set("portao_validade.resultado_se_falhar", lambda v: v.replace("Inválido (artefato) para ", "Inválido (artefato) para autocorrelação na coleta, ")))),
    ("prova do horário com 6 itens", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite", lambda v: v + ["um sexto critério"])),
    ("prova do horário com os itens trocados de ordem", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite", lambda v: [v[1], v[0]] + v[2:])),
    ("prova do horário com precisão de 16 s", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite",
                                                   lambda v: [v[0].replace("(15 s com", "(16 s com")] + v[1:])),
    ("prova do horário verificável só com servidor do projeto", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite",
                                                                    lambda v: [v[0], v[1].replace("sem chave nem servidor sob controle do projeto", "com o servidor do projeto")] + v[2:])),
    ("prova do horário: atraso forçado só tira alguns", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite",
                                                            lambda v: v[:2] + [v[2].replace("todos os ciclos selados tarde", "a maioria dos ciclos selados tarde")] + v[3:])),
    ("prova do horário conferida pelo próprio analisador", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite",
                                                               lambda v: v[:3] + [v[3].replace("por script que não importa o analisador", "pelo analisador")] + v[4:])),
    ("prova do horário decidida sem método", _set("rodada_alvo._status_por_campo.prova_do_horario_do_selo", "decidido")),
    ("LSB: R0 troca de número quando falta resposta", _set("alvo.convencao_lsb", lambda v: v.replace("sem trocar de número", "passando para a rodada anterior"))),
    ("LSB: R* tirado da resposta", _set("alvo.convencao_lsb", lambda v: v.replace("R_esperado = R* = R0 do registro de lacre + deslocamento_R_estrela",
                                                                               "R* = campo round da resposta mais recente"))),
    ("comando_analisador volta", _set("exame_de_admissao_comandos.comando_analisador", "python3 {analisador} {dados} {saida_json}")),
    ("chamada do analisador com shell", _set("exame_de_admissao_comandos.chamada_analisador", lambda v: v.replace("subprocess sem shell", "subprocess com shell=True"))),
    ("chamada do analisador sem parâmetros nem assinatura", _set("exame_de_admissao_comandos.chamada_analisador", lambda v: v.replace(
        "arquivo_analisador, parametros, assinatura, dados, saida_json", "arquivo_analisador, dados, saida_json"))),
    ("chamada do analisador herda o ambiente", _set("exame_de_admissao_comandos.chamada_analisador", lambda v: v.replace(
        "ambiente mínimo (só PATH e LANG)", "o ambiente de quem dispara"))),
    ("chamada do analisador sem os campos da saida_json", _set("exame_de_admissao_comandos.chamada_analisador", lambda v: v.replace(
        "\"rejeita_nulo\" (booleano", "o resultado ("))),
    ("chamada do analisador com argumento livre", _set("exame_de_admissao_comandos.chamada_analisador", lambda v: v.replace(
        "nenhum outro argumento, opção ou variável de ambiente", "os argumentos extras de comando_extra"))),
    ("arquivo_analisador absoluto", _analisador("/opt/analisador.py", sha="ab" * 32)),
    ("arquivo_analisador fora do repositório com ..", _analisador("../fora/analisador.py", sha="ab" * 32)),
    ("arquivo_analisador que não é .py", _analisador("analises/poder/regra_decisao_f1.saida.txt", sha="ab" * 32)),
    ("sha256_analisador que não confere com o disco", _analisador(ARQ_EXEMPLO_ANALISADOR, sha="ab" * 32)),
    ("arquivo_analisador não é texto", _seq(_set("exame_de_admissao_comandos.arquivo_analisador", 123))),
    ("arquivo_simulador não é texto", _set("exame_de_admissao_comandos.arquivo_simulador", ["python3", "sim.py"])),
    ("comando_simulador volta", _set("exame_de_admissao_comandos.comando_simulador", "python3 sim.py {semente} {eps} {saida} {cenario}")),
    ("sha256_simulador que não confere com o disco", _programa("simulador", ARQ_EXEMPLO_ANALISADOR, sha="cd" * 32)),
    ("simulador fora do repositório", _programa("simulador", "../simulador.py", sha="cd" * 32)),
    ("chamada do simulador com argumento livre", _set("exame_de_admissao_comandos.chamada_simulador", lambda v: v.replace(
        "nenhum outro argumento, opção ou variável de ambiente", "os argumentos extras de opcoes_simulador"))),
]
# Mutações por sinônimo (rodadas 4 e 6): a checagem de sentido e a lista de palavras não as pegam; só a trava de texto (TRAVAS_TEXTO).
# Ficam aqui para provar que a trava de texto pega cada uma e para deixar escrito o limite da checagem de sentido.
MUTACOES_TEXTO = [
    ("V_SIL com kappa local inferior a 2", _set("regra_decisao.conjunto_V_SIL", lambda v: v.replace(
        "todos os ciclos SILENCIO válidos", "todos os ciclos SILENCIO válidos e com kappa local inferior a 2"))),
    ("V_SIL nos 95% centrais", _set("regra_decisao.conjunto_V_SIL", lambda v: v.replace("média de d^2 nesses ciclos", "média de d^2 nos 95% centrais"))),
    ("V_SIL com min(d^2, 9n/4)", _set("regra_decisao.conjunto_V_SIL", lambda v: v.replace("média de d^2 nesses ciclos", "média de min(d^2, 9n/4) nesses ciclos"))),
    ("S de fonte física com d^2 moderado", _set("regra_decisao.conjunto_S_V_rand_V_TS", lambda v: v.replace(
        "PEDIDO e PERGUNTA de fonte física", "PEDIDO e PERGUNTA de fonte física com d^2 moderado"))),
    ("slot: lacre de reposição vale como ciclo do slot", _set("calendario_datas.regra_slot",
                                                            lambda v: v + "; o lacre de reposição feito depois de um abandono vale como ciclo do slot")),
    ("perda: reinícios programados isentos", _set("tetos_perdas.perda", lambda v: v + "; reinícios programados também ficam isentos")),
    ("desvio: quedas do provedor viram lacuna", _set("tetos_perdas.desvio", lambda v: v + "; quedas atribuídas ao provedor viram lacuna")),
    ("unidade: ciclo do calendário primário", _set("tetos_perdas.unidade", "ciclo do calendário primário (um por minuto, qualquer braço)")),
    ("lacre sem sorteio: valem os do primeiro dia", _set("tetos_perdas.lacre_sem_sorteio", lambda v: v + "; valem os do primeiro dia")),
    ("LSB: relay lento usa o randomness dele", _set("alvo.convencao_lsb", lambda v: v + "; se o relay estiver lento, usa-se o campo randomness dele")),
    ("autocorrelação na coleta só informativa com poucos pares", _set("portao_validade.autocorrelacao_coleta",
                                                                     lambda v: v + "; com pares(h) inferiores a 2000 o critério é só informativo")),
    # rodada 6: campos que o auditor citou e outros que decidem exclusão ou classificação, qualquer status
    ("health test: alarme isolado revisto pelo operador", _set("health_tests.bloco_reprovado",
                                                              lambda v: v + "; um alarme isolado é revisto pelo operador, que pode reabilitar o bloco")),
    ("health test: bloco vira desvio", _set("health_tests.bloco_reprovado", lambda v: v.replace("conta como lacuna", "conta como lacuna ou desvio, conforme o caso"))),
    ("fim de ciclo: falha da rede local vira lacuna", _set("falha_tlock_prazo.regra_fim_ciclo", lambda v: v + "; falha atribuída à rede local vira lacuna")),
    ("frescor de R0: tolerância ampliada à noite", _set("rodada_alvo.regra_frescor_R0", lambda v: v + "; à noite a idade máxima dobra")),
    ("V_dec dos injetados com d^2 moderado", _set("portao_validade.V_dec_injetados", lambda v: v.replace("V_rand = soma de d_i^2 nos M_inj", "V_rand = soma de d_i^2 moderados nos M_inj"))),
    ("V_SIL: média aparada", _set("regra_decisao.conjunto_V_SIL", lambda v: v.replace("média de d^2 nesses ciclos", "média aparada de d^2 nesses ciclos"))),
    ("calibração: tolerância de 10% nos tetos", _set("calibracao.criterio_reprovacao", lambda v: v + "; com tolerância de 10% em cada teto")),
    ("modelo do exame com rho medido", _set("exame_de_admissao.modelo_ruido_calibrado", lambda v: v.replace(
        "coeficiente de lag 1 igual a calibracao.rho_lag1_ic_sup (o limite superior, o lado conservador)", "coeficiente de lag 1 igual ao rho medido"))),
    ("PRNG: subtipo escolhido pelo daemon", _set("bracos_detalhe.prng_subtipo", "escolhido pelo daemon conforme a fila de PEDIDO e PERGUNTA")),
    ("S4: N oficial fixo", _set("secundarias.s4_distribuicao_n_oficial", "N oficial = 10^6 em todos os ciclos")),
    ("prova do horário: atraso forçado com ressalva", _set("rodada_alvo.prova_do_horario_do_selo.criterio_aceite",
                                                          lambda v: v[:2] + [v[2] + ", ressalvados os do primeiro dia"] + v[3:])),
    ("prova do horário: método preenchido", _set("rodada_alvo.prova_do_horario_do_selo.metodo", "carimbo RFC 3161 de uma autoridade escolhida no dia")),
    ("ciclo k com deslocamento", _set("calendario_datas.regra_ciclo_k", lambda v: v.replace("+ 60 * k", "+ 60 * k + 30"))),
    ("limites da coleta: regra sem Bonferroni", _set("portao_validade.autocorrelacao_coleta_limites.regra", lambda v: v.replace(
        "(Bonferroni sobre os 10 lags e o R^2)", "(sem correção)"))),
]
# Controles positivos: valores do dia bem formados têm de passar (com e sem as travas). Sem eles,
# uma mutação de formato poderia reprovar por outro motivo e o teste não provaria nada.
CONTROLES_POSITIVOS = [
    ("datas válidas (início em 2027-01-15)", _datas(1800000000)),
    ("hashes válidos", _set("banco_chamadas.sha256_banco", "ab" * 32)),
    ("analisador e simulador reais com o SHA-256 do disco", _seq(_analisador(ARQ_EXEMPLO_ANALISADOR),
                                                                 _programa("simulador", ARQ_EXEMPLO_ANALISADOR))),
    ("texto travado com espaços duplos e acento decomposto (a normalização não muda a impressão)",
     _set("tetos_perdas.desvio", lambda v: unicodedata.normalize("NFD", v.replace(" ", "  ")))),
    ("kappa 1,3 com k_inj e eps_inj da fórmula", _kappa(1.3)),
    ("autocorrelação 0,02 nos 10 lags, IC de Bartlett, p do Ljung-Box", _autoc([0.02] * 10)),
]
# Mutações que só a trava pega (status, chaves, ou acréscimo de texto que não tira nenhuma frase exigida pela
# checagem de sentido); as demais têm de reprovar também com as travas desligadas. Desde a rodada 6 a lista
# de palavras (BANIDAS) só avisa, então as cláusulas de exceção acrescentadas no fim de um campo, que antes
# ela reprovava, entram aqui: quem as segura é TRAVAS_TEXTO.
SO_TRAVA = {
    "tetos_perdas promovido a decidido", "campo decidido novo nas zonas", "campo novo calibracao.kappa_hat_alternativo",
    "campo novo tetos_perdas.teto_perdas_alternativo 2880", "campo novo ots.folga_alternativa_s 0", "bloco novo",
    "campo tirado: regra_decisao.conjunto_V_SIL",
    "LSB com exceção no fim", "slot: o anterior pode ser descartado", "slot com exceção no fim", "perda com exceção no fim",
    "lacuna inclui a rede local fora", "lacuna inclui a falha da cifragem", "desvio com exceção no fim",
    "lacre sem sorteio com exceção no fim", "contagem com exceção no fim", "V_SIL exceto |d| > 3 sigma",
    "V_SIL sem os d^2 altos, sem palavra de exceção", "V_SIL sem os outliers", "T menos os perdidos por queda de energia",
    "T só quando houver mais de 10 perdidos", "autocorrelação na coleta com exceção",
}


def _registro_teste(seq, anterior, digest, motivo="motivo de teste com mais de vinte caracteres"):
    return canonico({"seq": seq, "anterior": anterior, "motivo": motivo, "sha256_travas": digest})


def testar_historico():
    """Devolve (n de casos, falhas): o histórico adulterado tem de reprovar; o íntegro, passar."""
    d1, d2 = "1" * 64, "2" * 64
    l1 = _registro_teste(1, "0" * 64, d1)
    l2 = _registro_teste(2, hashlib.sha256(l1.encode("utf-8")).hexdigest(), d2)
    h2 = hashlib.sha256(l2.encode("utf-8")).hexdigest()
    l2_mot = l2.replace("motivo de teste", "motivo reescrito")
    l2_sem = _registro_teste(2, hashlib.sha256(l1.encode("utf-8")).hexdigest(), d2, motivo="ok")
    casos = [("histórico íntegro (controle)", [l1, l2], d2, h2, False),
             ("histórico vazio", [], d2, h2, True),
             ("travas coladas à mão, sem registro", [l1, l2], "3" * 64, h2, True),
             ("registro antigo reescrito (cadeia quebrada)", [l1.replace("motivo de teste", "motivo trocado"), l2], d2, h2, True),
             ("último registro reescrito", [l1, l2_mot], d2, h2, True),
             ("registro sem motivo", [l1, l2_sem], d2, hashlib.sha256(l2_sem.encode("utf-8")).hexdigest(), True),
             ("registro do meio apagado", [l2], d2, h2, True)]
    falhas = []
    for desc, linhas, dig, cab, deve_reprovar in casos:
        if bool(conferir_historico(linhas, dig, cab)) != deve_reprovar:
            falhas.append(desc)
    return len(casos), falhas


def testar_mutacoes(P, S, PARAM):
    """Devolve (n com travas, n sem travas, passaram com travas, passaram sem travas, controles que reprovaram)."""
    base, _, _ = validar(P, S, PARAM)
    if base:
        return None, None, [], [], []
    controles_falhos = []
    for desc, f in CONTROLES_POSITIVOS:
        Q = copy.deepcopy(P)
        f(Q)
        for travas in (True, False):
            e, _, _ = validar(Q, S, PARAM, checar_travas=travas)
            if e:
                controles_falhos.append(f"{desc} ({'com' if travas else 'sem'} travas): {e[0]}")
    passaram, passaram_sem = [], []
    n_sem = 0
    for desc, f in MUTACOES + MUTACOES_TEXTO:
        Q = copy.deepcopy(P)
        f(Q)
        e, _, _ = validar(Q, S, PARAM)
        if not e:
            passaram.append(desc)
        if desc not in SO_TRAVA and desc not in {d for d, _ in MUTACOES_TEXTO}:
            n_sem += 1
            e2, _, _ = validar(Q, S, PARAM, checar_travas=False)
            if not e2:
                passaram_sem.append(desc)
    return len(MUTACOES) + len(MUTACOES_TEXTO), n_sem, passaram, passaram_sem, controles_falhos


# ---------------------------------------------------------------- execução
def ler_historico():
    try:
        return [l for l in HISTORICO.read_text(encoding="utf-8").split("\n") if l.strip()]
    except OSError:
        return []


def imprimir_travas(P, arq, motivo):
    """Grava o registro no histórico (se algo mudou) e imprime as travas para colar no validador."""
    trav, stat, chaves = travas_atuais(P)
    novo = digest_travas(trav, stat, chaves)
    linhas = ler_historico()
    ultimo = json.loads(linhas[-1]) if linhas else {}
    if ultimo.get("sha256_travas") == novo:
        print(f"# nada mudou desde o último registro do histórico (seq {ultimo.get('seq')}); nenhum registro gravado")
    else:
        erros_h = conferir_historico(linhas, ultimo.get("sha256_travas"), hashlib.sha256(linhas[-1].encode("utf-8")).hexdigest()) if linhas else []
        if erros_h:
            print("ERRO: o histórico das travas já está quebrado; conserte antes de gravar:\n  - " + "\n  - ".join(erros_h))
            sys.exit(1)
        mud = []
        for k in sorted(set(trav) | set(TRAVAS_TEXTO)):
            if trav.get(k) != TRAVAS_TEXTO.get(k):
                bl, campo = k.split(".", 1)
                mud.append({"campo": k, "antes": TRAVAS_TEXTO.get(k), "depois": trav.get(k),
                            "texto_novo": normalizar(P[bl][campo]) if k in trav else None})
        registro = {
            "seq": len(linhas) + 1,
            "anterior": hashlib.sha256(linhas[-1].encode("utf-8")).hexdigest() if linhas else "0" * 64,
            "data_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "versao": P.get("versao"),
            "arquivo": arq.resolve().relative_to(RAIZ).as_posix(),
            "sha256_arquivo": hashlib.sha256(arq.read_bytes()).hexdigest(),
            "motivo": " ".join(motivo.split()),
            "mudancas_texto": mud,
            "mudancas_status": {k: [STATUS_REF.get(k), stat.get(k)] for k in sorted(set(stat) | set(STATUS_REF)) if STATUS_REF.get(k) != stat.get(k)},
            "mudancas_chaves": {k: [CHAVES_REF.get(k), chaves.get(k)] for k in sorted(set(chaves) | set(CHAVES_REF)) if CHAVES_REF.get(k) != chaves.get(k)},
            "sha256_travas": novo,
        }
        linha = canonico(registro)
        with HISTORICO.open("a", encoding="utf-8") as fh:
            fh.write(linha + "\n")
        linhas.append(linha)
        print(f"# registro {registro['seq']} gravado em config/travas-historico.jsonl ({len(mud)} campo(s) de texto, "
              f"{len(registro['mudancas_status'])} status, {len(registro['mudancas_chaves'])} bloco(s) com chaves mudadas)")
    print(f"# gerado por --imprimir-travas a partir da versão {P.get('versao')}; cole abaixo da linha de travas do validador")
    print(f"HISTORICO_CABECA = {hashlib.sha256(linhas[-1].encode('utf-8')).hexdigest()!r}" if linhas else "HISTORICO_CABECA = None")
    for nome, dic in (("TRAVAS_TEXTO", trav), ("STATUS_REF", stat), ("CHAVES_REF", chaves)):
        print(f"{nome} = {{")
        for k in sorted(dic):
            print(f"    {k!r}: {dic[k]!r},")
        print("}")


def main():
    ap = argparse.ArgumentParser(description="Validador de config/parametros-porteiro.json (T-054)", allow_abbrev=False)
    ap.add_argument("--arquivo", help="caminho do arquivo de parâmetros a validar (padrão: config/parametros-porteiro.json)")
    ap.add_argument("--pre-selo", action="store_true", help="exigido antes do /selar --tipo parametros")
    ap.add_argument("--imprimir-travas", action="store_true", help="grava o registro no histórico e imprime as travas")
    ap.add_argument("--motivo", help="obrigatório com --imprimir-travas: por que o texto mudou")
    a = ap.parse_args()
    arq = Path(a.arquivo) if a.arquivo else ARQ_PADRAO
    try:
        P = json.loads(arq.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERRO: não consegui ler {arq.name}: {e}")
        sys.exit(1)

    if a.motivo is not None and not a.imprimir_travas:
        print("ERRO: --motivo só vale com --imprimir-travas")
        sys.exit(1)
    if a.imprimir_travas:
        if a.pre_selo:
            print("ERRO: --imprimir-travas não combina com --pre-selo")
            sys.exit(1)
        if arq.resolve() != ARQ_PADRAO.resolve():
            print("ERRO: --imprimir-travas só vale para config/parametros-porteiro.json (o histórico é dele)")
            sys.exit(1)
        if not a.motivo or len("".join(a.motivo.split())) < MOTIVO_MIN:
            print(f'ERRO: --imprimir-travas exige --motivo "..." com pelo menos {MOTIVO_MIN} caracteres não brancos; '
                  "o motivo vai para config/travas-historico.jsonl")
            sys.exit(1)
        imprimir_travas(P, arq, a.motivo)
        return

    pre = a.pre_selo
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
    erros += conferir_historico(ler_historico(), digest_travas(TRAVAS_TEXTO, STATUS_REF, CHAVES_REF), HISTORICO_CABECA)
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
        if "acc_lim" in R:
            L_ = R["acc_lim"]
            print(f"  autocorrelação na coleta: rho_cal_max {R['acc_rho_cal_max']:.4f}, pares_min {L_['pares_min']}, z {L_['z_coleta']}, "
                  f"teto_rho {L_['teto_rho']}, teto_r2 {L_['teto_r2']}; P(reprova | AR(1) rho = 0,2) ~ {R['acc_poder02']:.3f} (aprox. normal)")
        for prog in ("simulador", "analisador"):
            if f"sha256_{prog}_disco" in R:
                print(f"  SHA-256 do arquivo_{prog} no disco = {R[f'sha256_{prog}_disco']}")

    print()
    print(f"Itens que não estão 'decidido' ({len(pendencias)}):")
    for st in ("proposto", "pendente_verificacao", "definido_no_selo"):
        itens = [p for s, p in pendencias if s == st]
        print(f"  {st} ({len(itens)}): " + (", ".join(itens) if itens else "-"))

    if R.get("avisos"):
        print()
        print(f"Avisos da lista de palavras ({len(R['avisos'])}; só aviso, não reprova e não é garantia: quem segura o texto é TRAVAS_TEXTO):")
        for av in R["avisos"]:
            print(f"  - {av}")

    n_mut, n_sem, passaram, passaram_sem, controles_falhos = testar_mutacoes(P, S, PARAM)
    n_hist, falhas_hist = testar_historico()
    print()
    print(f"Teste do histórico das travas: {n_hist - len(falhas_hist)} de {n_hist} casos certos (adulterados reprovam, o íntegro passa)")
    for d in falhas_hist:
        erros.append(f"teste do histórico das travas errou no caso: {d}")
    if n_mut is None:
        print("Teste de mutações: não rodou (o arquivo base já reprova)")
    else:
        print(f"Controles positivos (valores do dia bem formados): {len(CONTROLES_POSITIVOS) - len({c.split(' (')[0] for c in controles_falhos})} "
              f"de {len(CONTROLES_POSITIVOS)} passaram com e sem as travas")
        for c in controles_falhos:
            erros.append(f"controle positivo reprovado: {c}")
        print(f"Teste de mutações: {n_mut - len(passaram)} de {n_mut} reprovadas com as travas; "
              f"{n_sem - len(passaram_sem)} de {n_sem} reprovadas sem as travas (só a checagem de sentido); "
              f"{n_mut - n_sem} só a trava pega (SO_TRAVA e os {len(MUTACOES_TEXTO)} sinônimos de MUTACOES_TEXTO)")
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
# gerado por --imprimir-travas a partir da versão 0.6.0; cole abaixo da linha de travas do validador
HISTORICO_CABECA = '9a8ddac5561c00c606a101ea045b14f2ac4d2f1b604a1eefd2406e1c27aa5dc6'
TRAVAS_TEXTO = {
    'abertura.aberturas_permitidas': '6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b',
    'abertura.antes_do_Z': '01013c45f49775f06160b12187850185081ea287e2c583802a2f609614740e84',
    'abertura.quem_dispara': '34c29e27bdd7220bb2d2eb31fe65535f081f4c460550549ead96755a4aa8beb8',
    'alvo.PEDIDO': '4523ca5e0bc061aa03e4bed33b1782a17dcec55580945a7a1506ae8be40f3ab5',
    'alvo.PERGUNTA': 'dfeb8c2b560b4ae8b35789db5408ef83a2903272dab7ee8374181f6517ac32b3',
    'alvo.SILENCIO': 'c04cfe23f986cc0c29be5f0c9caf47653c2889cafb5ada9c6fd88495fd21aaca',
    'alvo.convencao_lsb': '05e97a3209a1221e8013f3be650d199fb85c0b713a03753f208c3b47b5165b51',
    'alvo.s_mais_1_significa': 'c29d7624495f56cc4ab3374cccb0486ef6cab91c38ecf95ae1add1966fd7a24f',
    'alvo.s_valores': '1a51d170d9dc3ba42a79066d68c3e49787212db3260397c2f8b8922ef2fe77f1',
    'alvo.verificacao_independente': '6bc3eb8c3522fde8dfe54f29aba4e061ec0a91060eb24ce1b35951124eb903f2',
    'banco_chamadas.n_textos_aprox': 'd59eced1ded07f84c145592f65bdf854358e009c5cd705f5215bf18697fed103',
    'banco_chamadas.regra': 'e754f1b9f9cf5b9f114f6c7b6ee5b2ae517cdd60f813da267ba67ec62acbbcd1',
    'bracos.bracos_primarios': 'bd37118577bee63f8b2a7728cd365c5f0d8c95059af796ed0e9bdfdd17b83f53',
    'bracos.fracao_marcados_pedido': 'a888fe9e2469182b8e3e3bca241d3189dc144349bc2d0ac64c56c444276e9763',
    'bracos.fracao_pedido': '221764976efe04132774d96b0253cc31434c5261737469324f222621baf34b20',
    'bracos.fracao_primario': 'b4af4e0d40391d3a00179d935c63b7e15ba8cd3dfa29f218dedc270bd3eb3e79',
    'bracos.fracao_prng': '7932a07a8cbc0885919d30c43799f0247ef96badbc79ba5427e6306232508c78',
    'bracos.fracao_silencio': 'a30a043314fa89294fa2c1c989a01fbb5329e5c085a5c5a8d27317656de24ae0',
    'bracos.fracoes': '8b17cd88e5b21707128a4a74b3b7af423aa2142a16cf78e91280822bf147679b',
    'bracos.gerador_do_sorteio': 'e26e295461e2ebc78c631f5bc222dab1c374486955b21f66eb9fec31a5620146',
    'bracos.o_que_se_sorteia': '1eae5e49d640d061f3961570f5130af714e373e93f499b54a15d11601fe10ead',
    'bracos_detalhe.prng_algoritmo': '4b77b0023c5d2ae4c8da19c3b7723498a72a63ca2b0e33491982158f82a80fd2',
    'bracos_detalhe.prng_fracao_subtipo_pedido': 'd2cbad71ff333de67d07ec676e352ab7f38248eb69c942950157220607c55e84',
    'bracos_detalhe.prng_semente_bytes': 'e29c9c180c6279b0b02abd6a1801c7c04082cf486ec027aa13515e4f3884bb6b',
    'bracos_detalhe.prng_semente_origem': 'af2a75c102cadfd9cc95327ce4ba2449e221995088041c5684eb399c921bf029',
    'bracos_detalhe.prng_subtipo': '3b32225d3548bdc2758b14c1c61edcbf95d0f36be3984e137c544de1ff48e892',
    'calendario.ciclos_calendario': '5be21fec7f4c958e2d23dc67d760036b956859a35612c89ff8bfbd766a094cad',
    'calendario.dias_coleta': '4a44dc15364204a80fe80e9039455cc1608281820fe2b24f1e5233ade6af1dd5',
    'calendario.fim': '94579ed29e21a07a418b8935a260f4e2c12fe73169970f0cedb7e8afaef93237',
    'calendario.sem_olhada_intermediaria': 'b5bea41b6c623f7c09f1bf24dcae58ebab3c0cdd90ad966bc43a45b44867e12b',
    'calendario_datas.regra_ciclo_k': 'bd7805419022b4d5e9146f0404ba83a8a4ce8118178e1ab622988453d7e39c67',
    'calendario_datas.regra_fim': 'c6e8c67224ae5fa2de1344649dc4ef986aa93b29540714b2a47672a5a3b1ea3b',
    'calendario_datas.regra_inicio': '8a56422377884afdf894deffaa0240392975383c2d0a8a1882e2edf62f797f20',
    'calendario_datas.regra_slot': '59cdb3f1a677a20d7d063f13ada86d48e1355a409a41d9d8be0a079eba1020ca',
    'calendario_datas.tolerancia_lacre_s': 'ef2d127de37b942baad06145e54b0c619a1f22327b2ebbcfbec78f5564afe39d',
    'calibracao.alfa_compat_ar1': '312b95ee5a344d2f7a16ad817ff70788980da6e30b9bb04b651d53847abd476f',
    'calibracao.criterio_reprovacao': '72d3c4c29617201c73e5033e6ef8061222d16559a94e9bb0a268e7cfa60c9066',
    'calibracao.formato_autocorrelacao': '13e882e503e72a3e3fc442c9332790eb120e748e2c1880ca269037cf55336fae',
    'calibracao.h_min_por_bit_min': '74234e98afe7498fb5daf1f36ac2d78acc339464f950703b8c019892f982b90b',
    'calibracao.kappa_max': 'fbd04e1aae9ce0b11a8946e2c9ac2619f7428a64d32d01eff61d809dcb70ee8e',
    'calibracao.kappa_min': '1e9d7c27c8bbc8ddf0055c93e064a62fa995d177fee28cc8fa949bc8a4db06f4',
    'calibracao.r2_previsao_lags_1_10_max': 'a888fe9e2469182b8e3e3bca241d3189dc144349bc2d0ac64c56c444276e9763',
    'calibracao.regra_autocorrelacao': '44af87d46884e306d0de86e321c58cc3e7a2134d2987dd762eb93c99c9742939',
    'calibracao.regra_h_min': '2268a58cd15ac50276df5014894a78ef7e61cad3fd8bbb26b8d8c2d34a5a9db7',
    'calibracao.regra_kappa_hat': '61967f3e5c06a045ffd91a42a73342a52fe7516e8da0a536320a0cbb55782751',
    'calibracao.regra_r2_previsao': 'eba079ab5b2402d12170117903b223093bd86061896a67d88a4f587d594b5f32',
    'calibracao.regra_rho_lag1_ic_sup': '5bd0c85636c029f431cf1d84d91016685b0fdfca007a36b58c47b09450b07d0b',
    'calibracao.rho_lag1_ic_sup_max': '44896b09365746b5f7167ee4d64988a38f7f4628803cbf86224e74eeb7c69e9d',
    'calibracao.rho_lags_2_10_ic_sup_max': '44896b09365746b5f7167ee4d64988a38f7f4628803cbf86224e74eeb7c69e9d',
    'calibracao.teste_compat_ar1': 'd06fe029ec4f72d643932789395f4335c7f01f41f99f1fd69050da6bedccaff4',
    'ciclo.bit_usado': '70c8694199889595e054f346610193243916a1ec8fd68608a523b705fbca44fa',
    'ciclo.ciclos_por_dia': 'a4ff3ad278c7b0575a8e32ae08eebfb327e37762cb1a2caa793c431b9b2ca2c6',
    'ciclo.duracao_s': '39fa9ec190eee7b6f4dff1100d6343e10918d044c75eac8f9e9a2596173f80c9',
    'ciclo.mascara_xor': '01c9f6bd136b0b90e97ac5ebd05ef901043930be72656009d57b053070955aa8',
    'ciclo.n_bits_por_ciclo': '6cce36d9f8a9e151b100234af75cca89d55bcb94c153f51847debdf1f39cae45',
    'ciclo.ordem_do_ciclo': '44d5614eb1b9db859eb7e989771805e128bf1a92ce86bc7e6a4de9f93f7522e3',
    'ciclo.taxa_amostragem_hz': '5d1dbce82e135ab816d7c6d1f5f9020b94000975fa77f0a349a5b4d226d82332',
    'exame_de_admissao.cenario_calibrado': '5a0aea59b6fbc11a2b9cd85ae9450710e80bac11815b03e772a2010be487c40e',
    'exame_de_admissao.cenario_referencia': '191c7771d37e834fb828c33966a059359354d3c0b452777120b67bc8cb824620',
    'exame_de_admissao.cenarios_estresse': '65ffc3ab0768ddb25f181f3d0d154b1704fa24fd8748fc9d6d2b8932a25fd3b4',
    'exame_de_admissao.eps_cobertura': '0216a784d21a97b5adc7088ce26634518426f7ad52bc3e21ef1f9ded1dbfda00',
    'exame_de_admissao.eps_poder_base': '4ff8a62e69999c22c18c7de2d1524a69c0aac287548742e3f42478f83f37bef7',
    'exame_de_admissao.eps_poder_formula': '6638928c4a4a925373b4aa0ab9801cb38be5770a1354baf6d7e0ac6cc98d44b0',
    'exame_de_admissao.intervalo_nulo': '6739325d0f33941c6e0cb84a776525561ba5bae6189c8409ceea7e083561ef9f',
    'exame_de_admissao.max_fracasso_cobertura': '4fc82b26aecb47d2868c4efbe3581732a3e7cbcc6c2efb32062c08170a05eeb8',
    'exame_de_admissao.min_cruzam_poder': 'ad48ff99415b2f007dc35b7eb553fd1eb35ebfa2f2f308acd9488eeb86f71fa8',
    'exame_de_admissao.modelo_ruido_calibrado': '1e01f7cfb7547299a5c0a0e2596e75266cdbf3a71d5af119382be9ad3b32cf5d',
    'exame_de_admissao.n_cobertura': 'ad57366865126e55649ecb23ae1d48887544976efea46a48eb5d85a6eeb4d306',
    'exame_de_admissao.n_exp_nulos_exame': '0f8eb4b72b6e0c9e88b388eb967b49e067ef1004bf07bffc22c3acb13b43580a',
    'exame_de_admissao.n_poder': 'ad57366865126e55649ecb23ae1d48887544976efea46a48eb5d85a6eeb4d306',
    'exame_de_admissao.referencia_pergunta': 'd13a69c1b6b63c1fa8a36d660083bd0f2eb94f871a9063d25bc05d38c69c6228',
    'exame_de_admissao.teto_estresse': '0b918943df0962bc7a1824c0555a389347b4febdc7cf9d1254406d80ce44e3f9',
    'exame_de_admissao_comandos.chamada_analisador': '5dfce1f4ecf9e90810b2f0914ae30d220a768b4142c7b9dbde585610c0866ebe',
    'exame_de_admissao_comandos.chamada_simulador': 'eba8bfbd481149e8341d0e4603d4569369be0f8c49a685ee56b7443515c2d6c2',
    'falha_tlock.conta_como': '81295d7815f22908b525e64bb55e52934e3ca81e7dc546665c0a59d00825b020',
    'falha_tlock.regra': '72248e27b2b0b2bf99ef1c37346d6ce434250b4a5da1490ce524e44a553c35bd',
    'falha_tlock.taxa_de_falha': '32e377747bbee5cd02b1787aae0c0faeb115d364c5423b5607f885be622419d4',
    'falha_tlock_prazo.contado_a_partir_de': 'dba811bcfc240cb4bd7d2a6113a94b2532acd8a3a69720b21d72c123e1c3165d',
    'falha_tlock_prazo.margem_minima_selo_s': 'e629fa6598d732768f7c726b4b621285f9c3b85303900aa912017db7617d8bdb',
    'falha_tlock_prazo.prazo_cifragem_fim_ciclo_s': 'd59eced1ded07f84c145592f65bdf854358e009c5cd705f5215bf18697fed103',
    'falha_tlock_prazo.prazo_retry_tlock_s': '4a44dc15364204a80fe80e9039455cc1608281820fe2b24f1e5233ade6af1dd5',
    'falha_tlock_prazo.regra_fim_ciclo': '64d8839e2d5b9fbaf1e19397c5aaa4b80de5ef5e9cfb01e641d1d4b2e525a00d',
    'fonte_de_bits.fase_de_teste_do_pipeline': '220d076c861cbacc772e014312af7910d97e62a8da463bbf49756c5664d472c5',
    'fonte_de_bits.plano_b': 'babca24de6ca002f84087f7a924b4d5738625fa996626d7f19e75d81dc199813',
    'fonte_de_bits.primaria': '2b4477997466a33b40e936eda075577feaf39d1c8eab9454d9442583e08975f3',
    'fonte_de_bits.proibido_como_fonte': '24a1c775c2b97be059fd2ca47f4cf3e7c33e5ee3916f61e14cb029ed1cfb55a1',
    'fonte_de_bits.sem_som_de_saida': 'b5bea41b6c623f7c09f1bf24dcae58ebab3c0cdd90ad966bc43a45b44867e12b',
    'health_tests.alfa_falso_alarme_log2': '246f6cb901d8d0892abe5753736edd8e27a6dfdf865eb79cfa4b891d7a24ca7d',
    'health_tests.bloco_reprovado': 'c689f32d75ac6ea8c5ec2fd0d6d35ed43c51075552f453ad3b0403283b70be58',
    'health_tests.janela_apt': 'e39eef82f61b21e2e7f762fcc4307358f165757f2e77ec855d6992f7e0191932',
    'health_tests.teste_proporcao_adaptativa': 'e5309ad1b4a92a1ad3c7828356a97b29b51e509b5f5926c5fb26a45a578d7c52',
    'health_tests.teste_repeticao': '1b1471e179eddbfc6e490808219283b3568a2ce715ef925487428562e793764c',
    'injecao.bracos': 'ff5f379247d56645faae337fe2b6e23f455b4e1e07b37fa2fce486d62c82810c',
    'injecao.contagem_medida': 'f90236379ace0455270935790d2c7abecc64d557330ba461055c5e224344b88d',
    'injecao.eps_injecao': 'aa63f092f4070e5c5225ebf2d139ba515bad693c8cb626ab89135d8cf3411067',
    'injecao.eps_injecao_formula': '7eb80f6b07f1c749c4a65dc0c3bb18e190abfdc89ec0c7f618f3a9f8c4fc6abb',
    'injecao.fracao_marcados_pedido': 'a888fe9e2469182b8e3e3bca241d3189dc144349bc2d0ac64c56c444276e9763',
    'injecao.k_inj_base': '27badc983df1780b60c2b3fa9d3a19a00e46aac798451f0febdca52920faaddf',
    'injecao.k_inj_formula': 'dd78af15b51d3f4cb9d2a1d26ab46281b977ef005a15cf388557dc2831a20d44',
    'injecao.onde': '1943d7b149253eb34f42879eaafeda4a1671d672f3012962d9a39ac5b419d438',
    'injecao.portao_ic_bilateral': 'b45898ec08623bcb9a13a8656cf546137cd5aaf7526fc3eb83e4a3f3b8e4b924',
    'injecao.z_ic_injecao': '86a2aa28766fff381b430891ec2feba6aa3ab2fe720b8c2587059c73973acf3e',
    'injecao_valores.regra': 'd8f6930aa735b78341f0a5189ed75db07d7762519a1add958d32067305bbedfa',
    'ots.cliente': '91713b522c9aa9d62324983b454e841418c2324edcc16724b739e34ce8c0ab6a',
    'ots.f_ots_s': 'b045dd9c18caa8be1e17a4b902152cc1fd292b242b7b9dd74ba8c40896239424',
    'ots.folga_horario_blocos_s': '3c5d8ca315f8c36d4cd4beecbc55b34c92a2d6eb1df730908df6f23dd2aa08f7',
    'ots.latencia_ots_max_s': '74234e98afe7498fb5daf1f36ac2d78acc339464f950703b8c019892f982b90b',
    'ots.regra_cobertura': '31502781dfa49ea29ef3ef11511bda5c8fc6eeb7afc8de319de8f063c68943fe',
    'persistencia.cifra_bloco': '8e39759f121d32b8818550b9d071a66061656001c7134c81348a9ca60954d536',
    'persistencia.copia_redundante': 'cfa46a11b1d0db0dbd352bea88af54ead551c91ee9e024a628af86f07773fdcc',
    'persistencia.fsync_arquivo_bloco': 'b5bea41b6c623f7c09f1bf24dcae58ebab3c0cdd90ad966bc43a45b44867e12b',
    'persistencia.fsync_diretorio_bloco': 'b5bea41b6c623f7c09f1bf24dcae58ebab3c0cdd90ad966bc43a45b44867e12b',
    'persistencia.fsync_log_apos_cada_registro': 'c0f5837b2876383e657bece81cc381a4f0152a9dd8ff666fb136907578038932',
    'persistencia.fsync_macos': 'da22d9df0b63d568685852604477795e0e0424459dfcb65186ee3b6743407ad1',
    'persistencia.regra_caminho_log': 'bd9d7de3cc28e66e1187c942f5d793614bf84d4850e965c308a6a11ba9b45657',
    'persistencia.regra_recuperacao': '57f99b7ce40d73fbf96e7f50558f22a8833ce4924af40148c473ceac162fb336',
    'portao_validade.V_dec_injetados': 'df978128460875aa44ed8fd0fca9a09e1c5dbf47b9529744f7aac1095603fd19',
    'portao_validade.autocorrelacao_coleta': 'f7fc3874cebf9977e8491a8f7b072159d044c55c1c4de5220b6463103eb063df',
    'portao_validade.autocorrelacao_coleta_limites': 'f0a956ca58f814ec85c4649efb89ace7ceec32d1e327f25e212a3cc5dda4e012',
    'portao_validade.calculado_antes_do_Z': 'b5bea41b6c623f7c09f1bf24dcae58ebab3c0cdd90ad966bc43a45b44867e12b',
    'portao_validade.estatistica_T': '1c5d77884de81e19eadc59cce2ca3c50b233b989b382e1eb8deefe0f18884df9',
    'portao_validade.itens': 'e6c465c193ed5a670fbd124c0bcb597490dee2e04312043919209a3c8f89822b',
    'portao_validade.limiar_T_preditivo': 'a416ea84421fa7e1351582da48235bac88380a337ec5cb5a9239dc7d57908b4b',
    'portao_validade.resultado_se_falhar': 'd0ffb33d77f00fca53c47a00b3d635f81aff2c51c11b9270d7dd9a92fcb64942',
    'portao_validade.tentativas_anteriores': '8973e4cdd7a45a6c99640fe7784949b42575d9596cbd3ca9ecf8eae297f27140',
    'referencias_eps.eps_pear': 'e539aebac7fd2ed8aba8854fedeaa65436962f8ee1c82341b394698f085b6496',
    'referencias_eps.eps_portreg': '5a9530d3c6d5faad6ba8afe16fb8e438df23865128370b2ec14ef622bb5f2ec9',
    'regra_decisao.V_SIL': '7ecb4240bdd9fff16a764458e15c39af00dd02713e1ae8d0c340518084522995',
    'regra_decisao.V_TS': '97fd511701c4a5bddc98f466c4df9eceb91dd4bde23371bb456da32560d1ef75',
    'regra_decisao.V_bin': 'dcf25d9f2b3c324867ca2fea75a37df8910aa7c9931446dfdd78270b0ad54baa',
    'regra_decisao.V_dec': '8898f411a3324e56387e16df63033556fcc4cf6fbfebe1cc9d30b4edf3aa0f55',
    'regra_decisao.V_rand': '906fef5c2fd5841af5fdf3b69ccdfd97ddadb8094a949c83d043e9fde8338e68',
    'regra_decisao.alfa': '07e17407c7918077774d46219a18f93114e778efe79c5e70ffffcc9784c2e75e',
    'regra_decisao.c_final': 'f1fdc1e70753e217ccba1dd8c0e2cf79219da6c8176c7ef52ee4dcf2b9671830',
    'regra_decisao.conjunto_S_V_rand_V_TS': '5d4f855f7be8d5e6a81281f72d49ab0e24f2e4541aeb9a4ff80eb1bb241e6a37',
    'regra_decisao.conjunto_V_SIL': '89d30d9a36e7693a7cbf91d541d3b599bdc09931e5e4de6fd713d11cbfef741b',
    'regra_decisao.d_por_ciclo': '220403b6ebb2426a34bc8e61315df0d07e4f54482c355aa553dc6be675c00b7a',
    'regra_decisao.eps_fracasso': '0216a784d21a97b5adc7088ce26634518426f7ad52bc3e21ef1f9ded1dbfda00',
    'regra_decisao.eps_sup': 'e414e1f341eec3429ad709103435b34a2ce2a0a7e210667fdca734232bed44cd',
    'regra_decisao.estatistica': '88fe2a6648d26d6fa31d06ac7d72bc5ea992a423a7859f88ef752836e3d5200a',
    'regra_decisao.estimativa': '18309daefc22438abd7889a1d4fa1d7d07ba4831a2793117c830546709058c90',
    'regra_decisao.olhadas': '5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9',
    'regra_decisao.ordem_V_TS': '89533f5bb9ed0b1f6e2cf8a5c0b9e63397e32a513789c90ad7558f56799ae954',
    'regra_decisao.p_empirico_decide': 'fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa',
    'regra_decisao.p_reportado': '64b015b6eff8ec42f9efe9c80f255fab2a2bc407dd8343124e55aa07c9db34cf',
    'regra_decisao.teste': '0eddf90e077445cd20c290ee53c7eec60d27be21329495130a7cabb45e14a455',
    'regra_decisao.time_slides': '2a30d3d0a516f36baf91a3066fdcc695a93352e203473fc76b8db787dd6f9f55',
    'regra_decisao.z_eps_sup': 'c169b5419799f1e80c8483cdd608637e14e33e8581518573e106d42db27e2458',
    'rodada_alvo.deslocamento_R_estrela': 'f5ca38f748a1d6eaf726b8a42fb575c3c71f1864a8143301782de13da2d9202b',
    'rodada_alvo.horario_rodada': '405036d8f5d9f483a2a257c059b95b84caba3e256fcf84e53106e191f9ad73a6',
    'rodada_alvo.max_idade_R0_s': 'ef2d127de37b942baad06145e54b0c619a1f22327b2ebbcfbec78f5564afe39d',
    'rodada_alvo.prova_do_horario_do_selo': 'cefa848aa6b2a71179a4849ca8a71059e24427a7e14d3330f00fdb4bc42dd1a4',
    'rodada_alvo.regra_frescor_R0': 'b00f809263aac429913521738787cb1077283d9bf9bdbeaed63c90b8d1fd3f54',
    'rodada_alvo.rejeicao_automatica': 'ab1bcb4974a355fca88fcc0a3fbaa213b1e67c63e261ff54abe0313d7eccd22e',
    'secundarias.lista': '1671b47f9eec38c384e99634e919a4c8677b9ae19c4fe2b77b098ac03b8c2734',
    'secundarias.rotulo': 'aa4f121df2a1622e0633369858d438a2c8c96d7eadb1958201bff251bdb21df0',
    'secundarias.s4_distribuicao_n_oficial': '933a21e463be6d04c457b99171032faa03ffdb40a6f2d2e576fd451217bd8e8e',
    'secundarias.s4_n_oficial_max': '6cce36d9f8a9e151b100234af75cca89d55bcb94c153f51847debdf1f39cae45',
    'secundarias.s4_n_oficial_min': '40510175845988f13f6162ed8526f0b09f73384467fa855e1e79b44a56562a58',
    'status_cego.cadencia_s': '39fa9ec190eee7b6f4dff1100d6343e10918d044c75eac8f9e9a2596173f80c9',
    'status_cego.janela_h': 'c2356069e9d1e79ca924378153cfbbfb4d4416b1f99d41a2940bfdb66c5319db',
    'status_cego.nunca_mostra': 'a8815ab25f94582c1d4684310f336e7f3045f12bedb244ddcce593abae8b6414',
    'tamanho.ciclos_injetados_esperados': '4a8596a7790b5ca9e067da401c018b3206befbcf95c38121854d1a0158e7678a',
    'tamanho.ciclos_primarios_planejados': '475416c10cbf4230ef4615b2311cb738f4c3ab4af7a4a3af3dd6724c20a53d10',
    'tamanho.ciclos_primarios_por_dia': '8f97d9164b8fa131f0361abbe49fe706d3abfd77663ed7939ee20d361a0c6a67',
    'tamanho.ciclos_primarios_sem_injecao': '0f68382292ad8876f26f98395e730327a690b653b3b93b291b56879798a7a554',
    'tamanho.ciclos_silencio_planejados': '8b34042b7a96b3ba94b27ad723ca8f57787eefbab2083b3098173c444aefbfdf',
    'tamanho.fracao_injetada': 'a7e46abf169710b34fe8898b950d57ec0863c3a4190e4b38c56b1f9f257d50e7',
    'tamanho.n_bits_planejado': '8487b1f3d6c8b5868c411b403855a5bfb99d95896317e4dcee430b118b61cdc7',
    'tamanho.n_bits_primario_sem_injecao': '2904e9ac5581462f575a2cc2923c2dc507a952951c7f7602bc91767f51520cc4',
    'teste_de_aceite.intervalo_fracao_marcados': 'b45898ec08623bcb9a13a8656cf546137cd5aaf7526fc3eb83e4a3f3b8e4b924',
    'teste_de_aceite.janela_cortes': '1e4dc34f0cbcf1a7551d3462184402177a33468db6ea94ffae972986b1caae86',
    'teste_de_aceite.janela_cortes_pos_selo_s': 'ef2d127de37b942baad06145e54b0c619a1f22327b2ebbcfbec78f5564afe39d',
    'teste_de_aceite.n_ciclos_injetor_ponta_a_ponta_min': '81a83544cf93c245178cbc1620030f1123f435af867c79d87135983c52ab39d9',
    'teste_de_aceite.n_cortes_energia': '39fa9ec190eee7b6f4dff1100d6343e10918d044c75eac8f9e9a2596173f80c9',
    'teste_de_aceite.partes': '5bfca9de054bf3468cc386d54b5e79b1321c936b7c00f97870c41ff1250871b6',
    'teste_de_aceite.predeterminacao_execucoes': 'd4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35',
    'teste_de_aceite.selo_sem_bloco_permitidos': '5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9',
    'tetos_perdas.desvio': '7ef6d4292e77165c5c3009df6e0cbc7cae477f06dbf3b236566ea18948418220',
    'tetos_perdas.fracao_teto_desvios': '312b95ee5a344d2f7a16ad817ff70788980da6e30b9bb04b651d53847abd476f',
    'tetos_perdas.fracao_teto_perdas': '0602d7c813c1f6e7351a5832730f29daf739674976caba8d9dd955be838d46ea',
    'tetos_perdas.lacre_sem_sorteio': 'b4a4ff7ac1d3a5428277c59c488caef2400e6dbc1bf0e1e8ea63b10fccadfa2a',
    'tetos_perdas.lacuna': '43d73fad43ccffd8b6cbf208dc7bdf33d931e0140747f08408d6eb19d6516522',
    'tetos_perdas.perda': 'df28029765836e25394ec04c0c9dd8e6e2828784080b8b32ffcb57940d55321f',
    'tetos_perdas.regra_contagem': 'a3729a4f59558d92b3dc4e54e9fca67843e6fb4c6aa3e5460d29409b5176ddee',
    'tetos_perdas.teto_desvios': '5ec1a0c99d428601ce42b407ae9c675e0836a8ba591c8ca6e2a2cf5563d97ff0',
    'tetos_perdas.teto_lacre_sem_sorteio': 'ef2d127de37b942baad06145e54b0c619a1f22327b2ebbcfbec78f5564afe39d',
    'tetos_perdas.teto_perdas': 'd829857eb1366e70be857a69886d1555af0d32681beab068afb93492c2e2b843',
    'tetos_perdas.unidade': '2f6edf4ba47d88ebee9f30d58e6a49d68df3640506fc861f7881d1ac5019f3a7',
    'tlock_implementacao.cifrar_ms_medio': '9400f1b21cb527d7fa3d3eabba93557a18ebe7a2ca4e471cfe5e4c5b4ca7f767',
    'tlock_implementacao.interop_tle_tlock_js': '74234e98afe7498fb5daf1f36ac2d78acc339464f950703b8c019892f982b90b',
    'tlock_implementacao.registro_tamanho_bytes': '74234e98afe7498fb5daf1f36ac2d78acc339464f950703b8c019892f982b90b',
    'tlock_implementacao.registro_tamanho_fixo': '5253d7d3af895c78c50afb4e5ebe26c5a30f7dee0919ad12c9b53c149ca887b4',
    'tlock_implementacao.testada': 'eed9c52940210a049a424f392cf2b75180f023755e1cabadde82475edc9835c4',
    'trava_de_tempo.beacon_id': '7444f77794d081a9a58b90b324db89b4d6bc1a17c0f416987fd9af3e8e21fdb3',
    'trava_de_tempo.cadeia': '39fee4d879f03f0542365dc0b40f6fe5b6a6f4f4da37a35c487a1c24ef082c79',
    'trava_de_tempo.chave_publica': 'd4c4a49bdbb154de280401367dcd4de0ee921180245db424beaa3fb287d166c1',
    'trava_de_tempo.chave_publica_no_codigo': 'cfad3a3a2ee00f8f340c15179d7983ebb587459d73e5fce54fa1ad7897f068c3',
    'trava_de_tempo.esquema': 'd52f71c58dd99f87f3eecc06e3f88a7695f0d056dd3667282dd2cc1350631ac4',
    'trava_de_tempo.genese_unix': '59668be230dd258b716a92776c3a06ecc90177a27c28eaeee606d3fdf06d71dd',
    'trava_de_tempo.group_hash': '8d5151be663dbaea2c2dd4094ff49b3efca345bc50e21ce890ed7a5b9281ab9b',
    'trava_de_tempo.limiar_league': 'ccbcc06d65839d404a8a67966c6b1fca60381c7b972ee8b265d5cad25cf6f8d0',
    'trava_de_tempo.periodo_s': '4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce',
    'trava_de_tempo.regra_rodada_liberacao': '62b11a980ec80cca0a00c6185ad820536cdc9184dab46c969fabd1894721987e',
    'trava_de_tempo.rodadas_de_liberacao_permitidas': '6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b',
    'zonas.Fracasso': '4eed5d92fea0e542b5a299df7f3aa72c2db0e1427a0648eefa4c917fb9435f09',
    'zonas.Inconclusivo': '7b4f78d8028a1bb9d83d76872be9898c6dd2822df746f866b97a4b1d36ccc42b',
    'zonas.Invalido': '5ce086855a6b8ac1a576c1b0b7ab057504ec2ab8001875b64cf0a9d3b300c46d',
    'zonas.Sucesso': '32aca848f1ce8ce376d286d4b10ffd8e9b1a202b4436bce4681119454877602e',
    'zonas.frase_obrigatoria': 'bb2d78eca69223f0cefdbd6d2756b808e9b36d062a655c63ffabbf64106d3788',
    'zonas.ordem': '22b0fdde23e374bd6a42449ae9d87f8909a2eee8863dc436d693a4e5299fc816',
    'zonas.publicacao': '7bb7c217762c42b7ca0265ec5328649757d8b1af67e1c31aef7c50e1b50e1a30',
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
    'exame_de_admissao_comandos.chamada_analisador': 'proposto',
    'exame_de_admissao_comandos.chamada_simulador': 'proposto',
    'falha_tlock': 'decidido',
    'falha_tlock_prazo': 'proposto',
    'fonte_de_bits': 'decidido',
    'health_tests': 'proposto',
    'injecao': 'decidido',
    'injecao_valores': 'definido_no_selo',
    'injecao_valores.regra': 'decidido',
    'ots': 'pendente_verificacao',
    'persistencia': 'decidido',
    'persistencia.caminho_log': 'definido_no_selo',
    'persistencia.fsync_macos': 'pendente_verificacao',
    'portao_validade': 'decidido',
    'portao_validade.V_dec_injetados': 'proposto',
    'portao_validade.autocorrelacao_coleta': 'proposto',
    'portao_validade.autocorrelacao_coleta_limites': 'proposto',
    'referencias_eps': 'decidido',
    'regra_decisao': 'decidido',
    'regra_decisao.conjunto_S_V_rand_V_TS': 'proposto',
    'regra_decisao.conjunto_V_SIL': 'proposto',
    'regra_decisao.ordem_V_TS': 'proposto',
    'rodada_alvo': 'pendente_verificacao',
    'rodada_alvo.horario_rodada': 'decidido',
    'rodada_alvo.max_idade_R0_s': 'proposto',
    'rodada_alvo.prova_do_horario_do_selo': 'pendente_verificacao',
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
    'trava_de_tempo.limiar_league': 'pendente_verificacao',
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
    'exame_de_admissao_comandos': ['arquivo_analisador', 'arquivo_simulador', 'chamada_analisador', 'chamada_simulador', 'sha256_analisador', 'sha256_simulador'],
    'falha_tlock': ['conta_como', 'regra', 'taxa_de_falha'],
    'falha_tlock_prazo': ['contado_a_partir_de', 'margem_minima_selo_s', 'prazo_cifragem_fim_ciclo_s', 'prazo_retry_tlock_s', 'regra_fim_ciclo'],
    'fonte_de_bits': ['fase_de_teste_do_pipeline', 'plano_b', 'primaria', 'proibido_como_fonte', 'sem_som_de_saida'],
    'health_tests': ['alfa_falso_alarme_log2', 'bloco_reprovado', 'janela_apt', 'teste_proporcao_adaptativa', 'teste_repeticao'],
    'injecao': ['bracos', 'contagem_medida', 'eps_injecao', 'eps_injecao_formula', 'fracao_marcados_pedido', 'k_inj_base', 'k_inj_formula', 'onde', 'portao_ic_bilateral', 'z_ic_injecao'],
    'injecao_valores': ['eps_inj', 'k_inj', 'regra'],
    'ots': ['cliente', 'f_ots_s', 'folga_horario_blocos_s', 'latencia_ots_max_s', 'regra_cobertura'],
    'persistencia': ['caminho_log', 'cifra_bloco', 'copia_redundante', 'fsync_arquivo_bloco', 'fsync_diretorio_bloco', 'fsync_log_apos_cada_registro', 'fsync_macos', 'regra_caminho_log', 'regra_recuperacao'],
    'portao_validade': ['V_dec_injetados', 'autocorrelacao_coleta', 'autocorrelacao_coleta_limites', 'calculado_antes_do_Z', 'estatistica_T', 'itens', 'limiar_T_preditivo', 'resultado_se_falhar', 'tentativas_anteriores'],
    'referencias_eps': ['eps_pear', 'eps_portreg'],
    'regra_decisao': ['V_SIL', 'V_TS', 'V_bin', 'V_dec', 'V_rand', 'alfa', 'c_final', 'conjunto_S_V_rand_V_TS', 'conjunto_V_SIL', 'd_por_ciclo', 'eps_fracasso', 'eps_sup', 'estatistica', 'estimativa', 'olhadas', 'ordem_V_TS', 'p_empirico_decide', 'p_reportado', 'teste', 'time_slides', 'z_eps_sup'],
    'rodada_alvo': ['deslocamento_R_estrela', 'horario_rodada', 'max_idade_R0_s', 'prova_do_horario_do_selo', 'regra_frescor_R0', 'rejeicao_automatica'],
    'secundarias': ['lista', 'rotulo', 's4_distribuicao_n_oficial', 's4_n_oficial_max', 's4_n_oficial_min'],
    'status_cego': ['cadencia_s', 'janela_h', 'nunca_mostra'],
    'tamanho': ['ciclos_injetados_esperados', 'ciclos_primarios_planejados', 'ciclos_primarios_por_dia', 'ciclos_primarios_sem_injecao', 'ciclos_silencio_planejados', 'fracao_injetada', 'n_bits_planejado', 'n_bits_primario_sem_injecao'],
    'teste_de_aceite': ['intervalo_fracao_marcados', 'janela_cortes', 'janela_cortes_pos_selo_s', 'n_ciclos_injetor_ponta_a_ponta_min', 'n_cortes_energia', 'partes', 'predeterminacao_execucoes', 'selo_sem_bloco_permitidos'],
    'tetos_perdas': ['desvio', 'fracao_teto_desvios', 'fracao_teto_perdas', 'lacre_sem_sorteio', 'lacuna', 'perda', 'regra_contagem', 'teto_desvios', 'teto_lacre_sem_sorteio', 'teto_perdas', 'unidade'],
    'tlock_implementacao': ['cifrar_ms_medio', 'interop_tle_tlock_js', 'registro_tamanho_bytes', 'registro_tamanho_fixo', 'testada'],
    'trava_de_tempo': ['beacon_id', 'cadeia', 'chave_publica', 'chave_publica_no_codigo', 'esquema', 'genese_unix', 'group_hash', 'limiar_league', 'periodo_s', 'regra_rodada_liberacao', 'rodada_liberacao', 'rodadas_de_liberacao_permitidas'],
    'zonas': ['Fracasso', 'Inconclusivo', 'Invalido', 'Sucesso', 'frase_obrigatoria', 'ordem', 'publicacao'],
}

if __name__ == "__main__":
    main()
