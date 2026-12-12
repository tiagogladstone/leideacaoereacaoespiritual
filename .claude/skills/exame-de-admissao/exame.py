#!/usr/bin/env python3
"""Exame de admissão do analisador do Porteiro (Plano Mestre §3.8; T-064 e T-157).

Todos os parâmetros vêm de config/parametros-porteiro.json (fonte única, T-054; --config muda o
caminho, para depurar: o relatório grava o config_sha256 dos bytes lidos, e a abertura só aceita relatórios
cujo config_sha256 é o SHA-256 dos parâmetros selados): alfa, número de nulos, intervalo e teto, cenários, N do poder e da cobertura, ε base e
fórmula do poder, mínimos, tamanho do experimento e o modelo de ruído calibrado. Não há default
fixo no código. Falta de chave no arquivo é erro explícito: pare e peça ao metodologo-reg.

O exame não conhece o formato dos dados e NÃO aceita comando livre (rodada 6 da revisão). Ele roda dois
ARQUIVOS Python: exame_de_admissao_comandos.arquivo_simulador e arquivo_analisador (caminhos relativos à raiz
do repositório, sem '..', dentro dele e terminados em .py: a mesma regra do validador e da abertura). Quando o
arquivo de parâmetros traz o caminho, --simulador e --analisador são RECUSADOS (saída 2); com o caminho null,
eles servem só para depurar, e o relatório que sai disso não abre lacre nenhum (a abertura exige relatórios
com o config_sha256 dos parâmetros selados e o analisador_sha256 de sha256_analisador). O exame monta ele
mesmo a chamada, com argumentos posicionais fixos:
  [sys.executable, "-I", <cópia do arquivo>, <argumentos posicionais>...]
em ambiente mínimo (env limpo, só PATH e LANG; cwd num diretório privado vazio). O -I tira PYTHONPATH,
o site do usuário e o diretório do script do caminho de importação. O arquivo é lido UMA vez: o SHA-256
certificado é o desses bytes, o exame grava esses mesmos bytes numa cópia somente-leitura num diretório
privado e executa a cópia (sem corrida entre o hash e a execução; a cópia é re-hasheada antes de cada
execução). O original mudar durante o exame reprova ("analisador_mudou_no_meio"). Um analisador em vários
arquivos precisa de um arquivo único que os reúna (só a biblioteca padrão e o que o interpretador já tem).
  - simulador: gera um experimento sintético completo (N cheio, M ciclos primários)
      python -I simulador.py <semente> <eps> <saida> <cenario> <modelo> <kappa> <rho> <n_ciclos> <n_bits>
        semente   inteiro; eps   efeito injetado (0 nos nulos); saida   caminho do arquivo a gravar
        cenario   calibrado_T060, A_ideal, B_inflada_4x, C_chamada_2x, D_estalos, E_deriva_ar09 ou F_bug_alvo_pares
        modelo    IID (A_ideal), AR1 ou AR10
        kappa     variância de d em unidades de n/4 (1 no IID; κ̂ no calibrado)
        rho       autocorrelações dos lags 1..p separadas por vírgula (0 no IID; um valor no AR1; dez no AR10)
        n_ciclos  M, ciclos primários sem injeção; n_bits   bits por ciclo
  - analisador: aplica a regra de decisão congelada e grava um JSON com
      "rejeita_nulo" (bool: zona Sucesso no teste final, Z_dec >= c_final; a F1 não tem olhada) e "zona"
      ("Sucesso", "Fracasso", "Inconclusivo" ou "Invalido")
      python -I analisador.py <parametros> <assinatura> <dados> <saida_json>
        parametros  cópia somente-leitura dos bytes do arquivo de parâmetros que o exame leu (os mesmos do config_sha256)
        assinatura  cópia somente-leitura de uma assinatura simulada no formato do drand (round, randomness,
                    signature), com round = trava_de_tempo.rodada_liberacao (1 se ainda null, com aviso)
      É o mesmo contrato da abertura, que passa os parâmetros selados e a assinatura real de R_fim.
  Se exame_de_admissao_comandos.sha256_analisador (ou sha256_simulador) estiver preenchido, o hash dos
  bytes lidos tem de ser igual a ele; senão, erro de uso (saída 2) antes de rodar nada. Os campos
  comando_simulador e comando_analisador do arquivo de parâmetros são IGNORADOS (só descrição); --sim-cmd
  e --ana-cmd não existem mais.

Ruído calibrado (exame_de_admissao.modelo_ruido_calibrado): d em unidades de √(n/4), AR(1) gaussiano
estacionário com variância κ̂ e lag 1 = rho_lag1_ic_sup. Se o Ljung-Box sobre os resíduos do AR(1) rejeitar
com alfa_compat_ar1 (p gravado pela T-060 em autocorrelacao_d_entre_ciclos.p_ljung_box_ar1, 9 graus de
liberdade; sem ele, erro de saída 2: o exame NÃO calcula, porque com autocorrelações só até o lag 10 o
resíduo do lag 10 exigiria o lag 11 e só se chegaria a 8 graus, contra os 9 do config), AR(10) gaussiano de Yule-Walker com as autocorrelações medidas, lag 1 trocado por
rho_lag1_ic_sup quando isso mantém o processo estacionário. Se kappa_hat, rho_lag1_ic_sup ou a
autocorrelação ainda forem null (a calibração T-060 não aconteceu), o exame roda no cenario_referencia
(A_ideal) e declara que NÃO é o exame de admissão válido (valido_para_admissao = false, saída 3).

Quatro partes, cada uma com o próprio critério:
  nulo        N experimentos nulos no cenário calibrado. Passa se as rejeições caem no intervalo
              binomial exato de 99% em torno de N·alfa (13 a 39 com N = 5.000).
  estresse    os mesmos N nulos em cada cenário de estresse (e no A_ideal como cenário nomeado, quando o
              calibrado é o principal). Só vale o teto unilateral (39 com N = 5.000): a V_dec é
              conservadora de propósito, e rejeitar menos que alfa nesses cenários não reprova.
  poder       n_poder conjuntos com eps = eps_poder_base × √max(1, κ̂), injetados às cegas (nomes
              opacos; a chave fica só na memória do exame durante as análises: no disco, antes delas, só o
              SHA-256 dela; o arquivo da chave é gravado depois). Passa se >= min_cruzam_poder
              cruzarem a fronteira final (rejeita_nulo).
  cobertura   n_cobertura conjuntos com eps = eps_cobertura (a escala do critério de fracasso). Passa se
              no máximo max_fracasso_cobertura caírem na zona Fracasso.
Em todas as partes, o arquivo original do analisador é re-hasheado ao fim; se mudou no meio, reprova.
O hash certificado é o dos bytes que o exame leu e executou (ver acima).

Só usa a biblioteca padrão. Código de saída: 0 passou e é válido, 1 reprovou, 2 erro de uso ou de
parâmetros, 3 passou, mas NÃO é o exame de admissão válido (cenário de referência por falta da calibração).
"""
import argparse, atexit, hashlib, json, math, os, random, secrets, shutil, subprocess, sys, tempfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

RAIZ = Path(__file__).resolve().parents[3]
CONFIG_PADRAO = RAIZ / "config" / "parametros-porteiro.json"
CENARIO_REFERENCIA_PADRAO = "A_ideal"
FORMULA_PODER = "eps_poder_base * sqrt(max(1, kappa_hat))"
ZONAS = {"Sucesso", "Fracasso", "Inconclusivo", "Invalido"}
N_LAGS = 10


def erro(msg):
    """Falha alto: mensagem em stderr e saída 2 (1 é reservado a 'reprovou')."""
    print(msg, file=sys.stderr)
    sys.exit(2)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------- binomial ----------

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


# ---------- modelo de ruído calibrado ----------

def levinson(rho):
    """Levinson-Durbin sobre as autocorrelações rho[0..p-1] (lags 1..p; lag 0 = 1).
    Devolve (coeficientes phi_1..phi_p, autocorrelações parciais, v = variância da inovação / variância)."""
    r = [1.0] + list(rho)
    phi, pacf, v = [], [], 1.0
    for k in range(1, len(r)):
        acc = r[k] - sum(phi[j] * r[k - 1 - j] for j in range(k - 1))
        kk = acc / v
        phi = [phi[j] - kk * phi[k - 2 - j] for j in range(k - 1)] + [kk]
        v *= 1.0 - kk * kk
        pacf.append(kk)
    return phi, pacf, v


def estacionario(rho):
    try:
        _, pacf, v = levinson(rho)
    except ZeroDivisionError:
        return False
    return all(abs(k) < 1 - 1e-9 for k in pacf) and v > 1e-9


def gerar_ar(m, kappa, rho, rng, queima=2000):
    """m valores de um AR(p) gaussiano estacionário de variância kappa e autocorrelações rho (lags 1..p),
    em unidades de √(n/4). Queima inicial descartada. É o gerador de referência do cenário calibrado."""
    phi, _, v = levinson(rho)
    p = len(phi)
    dp = math.sqrt(kappa * v)
    x = [rng.gauss(0, math.sqrt(kappa))]  # início: variância estacionária no lag 0, zeros nos demais
    x = x + [0.0] * (p - 1)
    out = []
    for t in range(queima + m):
        novo = sum(phi[j] * x[j] for j in range(p)) + rng.gauss(0, dp)
        x = [novo] + x[:-1]
        if t >= queima:
            out.append(novo)
    return out


def resolver_modelo(cal, alfa_compat):
    """Decide AR(1) ou AR(10) com os valores da calibração; devolve dict com modelo, kappa e rho."""
    kappa, ic1, ac = cal["kappa_hat"], cal["rho_lag1_ic_sup"], cal["autocorrelacao_d_entre_ciclos"]
    for nome, v in (("kappa_hat", kappa), ("rho_lag1_ic_sup", ic1)):
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v):
            erro(f"ERRO: calibracao.{nome} nao e um numero: {v!r}")
    if kappa <= 0:
        erro(f"ERRO: calibracao.kappa_hat deve ser positivo: {kappa}")
    if not (-1 < ic1 < 1):
        erro(f"ERRO: calibracao.rho_lag1_ic_sup fora de (-1, 1): {ic1}")
    if (not isinstance(ac, dict) or not isinstance(ac.get("K"), int) or ac["K"] <= N_LAGS + 1
            or not all(isinstance(ac.get(c), list) and len(ac[c]) == N_LAGS for c in ("rho", "ic_sup"))):
        erro("ERRO: calibracao.autocorrelacao_d_entre_ciclos fora do formato "
                 f"(K inteiro > {N_LAGS + 1}, rho e ic_sup com {N_LAGS} valores cada)")
    rho = [float(x) for x in ac["rho"]]
    if not all(abs(x) < 1 for x in rho):
        erro("ERRO: autocorrelacao_d_entre_ciclos.rho tem valor fora de (-1, 1)")
    if abs(ac["ic_sup"][0] - ic1) > 1e-12:
        erro("ERRO: autocorrelacao_d_entre_ciclos.ic_sup[0] difere de rho_lag1_ic_sup")
    p_exato = ac.get("p_ljung_box_ar1")
    if p_exato is None:
        erro("ERRO: calibracao.autocorrelacao_d_entre_ciclos.p_ljung_box_ar1 ausente. A T-060 grava o p do "
             "Ljung-Box nos residuos do AR(1), lags 1 a 10, 9 graus de liberdade (calibracao.teste_compat_ar1); "
             "o exame nao aproxima. Pare e peca ao metodologo-reg.")
    if not isinstance(p_exato, (int, float)) or isinstance(p_exato, bool) or not 0 <= p_exato <= 1:
        erro(f"ERRO: p_ljung_box_ar1 invalido: {p_exato!r}")
    lb = {"p": p_exato, "metodo": "p do Ljung-Box gravado na calibracao (T-060), 9 graus de liberdade"}
    lb["alfa_compat_ar1"] = alfa_compat
    if lb["p"] >= alfa_compat:
        return {"modelo": "AR1", "kappa": kappa, "rho": [ic1], "ljung_box": lb}
    troca = [ic1] + rho[1:]
    if estacionario(troca):
        usado, nota = troca, "lag 1 trocado por rho_lag1_ic_sup"
    elif estacionario(rho):
        usado, nota = rho, "lag 1 mantido como medido: a troca por rho_lag1_ic_sup tira o processo da estacionariedade"
    else:
        erro("ERRO: as autocorrelacoes medidas nao formam um AR(10) estacionario; "
                 "o modelo calibrado nao existe, pare e peca ao metodologo-reg")
    return {"modelo": "AR10", "kappa": kappa, "rho": usado, "ljung_box": lb, "nota": nota}


# ---------- parâmetros do arquivo ----------

OBRIGATORIAS = [
    ("regra_decisao", "alfa"), ("regra_decisao", "c_final"), ("regra_decisao", "olhadas"),
    ("ciclo", "n_bits_por_ciclo"), ("tamanho", "ciclos_primarios_sem_injecao"),
    ("calibracao", "kappa_hat"), ("calibracao", "rho_lag1_ic_sup"),
    ("calibracao", "autocorrelacao_d_entre_ciclos"), ("calibracao", "alfa_compat_ar1"),
    ("exame_de_admissao", "n_exp_nulos_exame"), ("exame_de_admissao", "cenario_calibrado"),
    ("exame_de_admissao", "modelo_ruido_calibrado"), ("exame_de_admissao", "cenario_referencia"),
    ("exame_de_admissao", "cenarios_estresse"), ("exame_de_admissao", "intervalo_nulo"),
    ("exame_de_admissao", "teto_estresse"), ("exame_de_admissao", "n_poder"),
    ("exame_de_admissao", "eps_poder_base"), ("exame_de_admissao", "eps_poder_formula"),
    ("exame_de_admissao", "min_cruzam_poder"), ("exame_de_admissao", "n_cobertura"),
    ("exame_de_admissao", "eps_cobertura"), ("exame_de_admissao", "max_fracasso_cobertura"),
]


def carregar_parametros(caminho):
    """Lê o arquivo de parâmetros e devolve tudo o que o exame usa, já conferido. Falha alto."""
    caminho = Path(caminho)
    if not caminho.is_file():
        erro(f"ERRO: arquivo de parametros ausente: {caminho}. Pre-requisito ausente.")
    bruto = caminho.read_bytes()  # a única leitura: o hash, o que se usa e o que o analisador recebe são estes bytes
    try:
        cfg = json.loads(bruto)
        assert isinstance(cfg, dict)
    except (ValueError, AssertionError) as e:
        erro(f"ERRO: {caminho} nao e JSON objeto valido: {e}")
    faltam = []
    for bloco, chave in OBRIGATORIAS:
        if not isinstance(cfg.get(bloco), dict) or chave not in cfg[bloco]:
            faltam.append(f"{bloco}.{chave}")
    if faltam:
        erro("ERRO: faltam chaves em " + str(caminho) + ": " + ", ".join(faltam)
                 + ". Pare e peca ao metodologo-reg; o exame nao usa default.")
    ex, cal, rd = cfg["exame_de_admissao"], cfg["calibracao"], cfg["regra_decisao"]
    for nome, v in (("alfa", rd["alfa"]), ("n_exp_nulos_exame", ex["n_exp_nulos_exame"]), ("n_poder", ex["n_poder"]),
                    ("n_cobertura", ex["n_cobertura"]), ("min_cruzam_poder", ex["min_cruzam_poder"]),
                    ("max_fracasso_cobertura", ex["max_fracasso_cobertura"]),
                    ("eps_poder_base", ex["eps_poder_base"]), ("eps_cobertura", ex["eps_cobertura"])):
        if not isinstance(v, (int, float)) or isinstance(v, bool) or v < 0:
            erro(f"ERRO: parametro invalido em {caminho}: {nome} = {v!r}")
    if rd["olhadas"] != 0:
        erro("ERRO: regra_decisao.olhadas deve ser 0 (a F1 nao tem olhada intermediaria)")
    if ex["eps_poder_formula"].replace(" ", "") != FORMULA_PODER.replace(" ", ""):
        erro(f"ERRO: eps_poder_formula = {ex['eps_poder_formula']!r}; o exame implementa {FORMULA_PODER!r}")
    if not isinstance(ex["cenarios_estresse"], list) or not all(isinstance(c, str) for c in ex["cenarios_estresse"]):
        erro("ERRO: exame_de_admissao.cenarios_estresse deve ser uma lista de nomes")
    alfa, n = rd["alfa"], ex["n_exp_nulos_exame"]
    lo, hi = intervalo_99(n, alfa)
    if list(ex["intervalo_nulo"]) != [lo, hi] or ex["teto_estresse"] != hi:
        erro(f"ERRO: o arquivo diz intervalo_nulo {ex['intervalo_nulo']} e teto_estresse {ex['teto_estresse']}, "
                 f"mas a binomial exata com N = {n} e alfa = {alfa} da {lo} a {hi}")
    if not 0 <= ex["min_cruzam_poder"] <= ex["n_poder"] or ex["max_fracasso_cobertura"] > ex["n_cobertura"]:
        erro("ERRO: min_cruzam_poder ou max_fracasso_cobertura fora de [0, N]")
    referencia = ex["cenario_referencia"].split()[0] if ex["cenario_referencia"] else ""
    if not referencia:
        erro("ERRO: exame_de_admissao.cenario_referencia vazio")

    vazios = [f"calibracao.{c}" for c in ("kappa_hat", "rho_lag1_ic_sup", "autocorrelacao_d_entre_ciclos") if cal[c] is None]
    P = {
        "alfa": alfa, "c_final": rd["c_final"], "n_nulos": n, "intervalo_nulo": [lo, hi], "teto_estresse": hi,
        "cenarios_estresse": list(ex["cenarios_estresse"]), "n_poder": ex["n_poder"],
        "eps_poder_base": ex["eps_poder_base"], "min_cruzam_poder": ex["min_cruzam_poder"],
        "n_cobertura": ex["n_cobertura"], "eps_cobertura": ex["eps_cobertura"],
        "max_fracasso_cobertura": ex["max_fracasso_cobertura"], "cenario_referencia": referencia,
        "n_ciclos": cfg["tamanho"]["ciclos_primarios_sem_injecao"], "n_bits": cfg["ciclo"]["n_bits_por_ciclo"],
        "versao_config": cfg.get("versao"), "config_sha256": hashlib.sha256(bruto).hexdigest(), "config_bytes": bruto,
        "comandos": cfg.get("exame_de_admissao_comandos") or {},
        "rodada_liberacao": (cfg.get("trava_de_tempo") or {}).get("rodada_liberacao"),
        "avisos": [],
    }
    if vazios:
        P.update(valido_para_admissao=False, cenario_principal=referencia, kappa_poder=1.0,
                 ruido={"modelo": "IID", "kappa": 1.0, "rho": [0.0]})
        P["avisos"].append("NAO e o exame de admissao valido: " + ", ".join(vazios) + " ainda null no arquivo de "
                           "parametros (a calibracao T-060 nao aconteceu). O exame roda no cenario de referencia "
                           f"{referencia} (d iid N(0,1)) e o resultado nao serve de portao nem de pre-requisito do selo.")
    else:
        ruido = resolver_modelo(cal, cal["alfa_compat_ar1"])
        P.update(valido_para_admissao=True, cenario_principal=ex["cenario_calibrado"], kappa_poder=ruido["kappa"], ruido=ruido)
    return P


def marcadores_ruido(P):
    r = P["ruido"]
    return {"modelo": r["modelo"], "kappa": repr(float(r["kappa"])), "rho": ",".join(repr(float(x)) for x in r["rho"]),
            "n_ciclos": P["n_ciclos"], "n_bits": P["n_bits"]}


# ---------- execução ----------

ENV_MINIMO = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "LANG": os.environ.get("LANG", "C.UTF-8")}


class Programa:
    """Um arquivo Python que o exame executa (simulador ou analisador), sob o contrato fixo da rodada 6.

    Os bytes são lidos UMA vez; o SHA-256 é o desses bytes; eles vão para uma cópia somente-leitura num
    diretório privado, e é a cópia que roda, como [sys.executable, "-I", cópia, *posicionais], com env
    mínimo. A cópia é re-hasheada antes de cada execução. Não há comando livre."""

    def __init__(self, papel, caminho, sha_esperado=None):
        self.papel = papel
        p = Path(caminho)
        if not p.is_file():
            erro(f"ERRO: arquivo do {papel} ausente: {caminho}")
        self.original = p.resolve()
        self.dados = self.original.read_bytes()  # a única leitura
        self.sha = hashlib.sha256(self.dados).hexdigest()
        if sha_esperado is not None and self.sha != sha_esperado:
            erro(f"ERRO: o SHA-256 do {papel} ({caminho}) difere de exame_de_admissao_comandos.sha256_{papel}; "
                 "o exame vale para um unico hash")
        self.dir = Path(tempfile.mkdtemp(prefix=f"exame-{papel}-"))  # 0700
        atexit.register(shutil.rmtree, str(self.dir), True)
        self.copia = self.dir / f"{papel}.py"
        self.copia.write_bytes(self.dados)
        self.copia.chmod(0o400)

    def comando(self, *args):
        return [sys.executable, "-I", str(self.copia), *[str(x) for x in args]]

    def mudou(self):
        """O arquivo original, relido agora, ainda tem o hash certificado?"""
        try:
            return hashlib.sha256(self.original.read_bytes()).hexdigest() != self.sha
        except OSError:
            return True

    def rodar(self, *args):
        if hashlib.sha256(self.copia.read_bytes()).hexdigest() != self.sha:
            erro(f"ERRO: a copia do {self.papel} mudou depois do hash; exame invalido")
        r = subprocess.run(self.comando(*args), capture_output=True, text=True, env=ENV_MINIMO, cwd=self.dir)
        if r.returncode != 0:
            erro(f"ERRO ao rodar o {self.papel}: {r.stderr.strip()[-300:]}")


class Insumos:
    """Os dois insumos fixos do analisador (rodada 6): cópia somente-leitura dos bytes do arquivo de parâmetros
    que o exame leu e uma assinatura simulada no formato do drand. Ficam num diretório privado e são
    re-hasheados antes de cada execução do analisador."""

    def __init__(self, P):
        self.dir = Path(tempfile.mkdtemp(prefix="exame-insumos-"))  # 0700
        atexit.register(shutil.rmtree, str(self.dir), True)
        rodada = P["rodada_liberacao"]
        if isinstance(rodada, bool) or not isinstance(rodada, int):
            P["avisos"].append("trava_de_tempo.rodada_liberacao ainda null: a assinatura simulada usa round = 1")
            rodada = 1
        sig = secrets.token_bytes(48)
        beacon = {"round": rodada, "randomness": hashlib.sha256(sig).hexdigest(), "signature": sig.hex()}
        self.bytes = {"parametros": P["config_bytes"], "assinatura": json.dumps(beacon).encode("utf-8")}
        self.caminhos = {}
        for nome, b in self.bytes.items():
            c = self.dir / f"{nome}.json"
            c.write_bytes(b)
            c.chmod(0o400)
            self.caminhos[nome] = c
        self.rodada = rodada

    def args(self):
        for nome, c in self.caminhos.items():
            if c.read_bytes() != self.bytes[nome]:
                erro(f"ERRO: a copia de {nome} entregue ao analisador mudou; exame invalido")
        return self.caminhos["parametros"], self.caminhos["assinatura"]


def simular(a, semente, eps, saida, cenario, P):
    """Contrato do simulador: <semente> <eps> <saida> <cenario> <modelo> <kappa> <rho> <n_ciclos> <n_bits>."""
    m = marcadores_ruido(P)
    a.simulador.rodar(semente, repr(float(eps)), Path(saida).resolve(), cenario, m["modelo"], m["kappa"], m["rho"],
                      m["n_ciclos"], m["n_bits"])


def analisar(prog, ins, dados, saida_json):
    """Contrato do analisador: <parametros> <assinatura> <dados> <saida_json> (o mesmo da abertura)."""
    saida_json = Path(saida_json).resolve()
    saida_json.unlink(missing_ok=True)
    prog.rodar(*ins.args(), Path(dados).resolve(), saida_json)
    if not saida_json.is_file():
        erro(f"ERRO: o analisador nao gravou {saida_json}")
    try:
        j = json.loads(saida_json.read_text())
    except ValueError as e:
        erro(f"ERRO: a saida do analisador nao e JSON: {e}")
    if not isinstance(j.get("rejeita_nulo"), bool):
        erro(f"ERRO: o analisador nao gravou o campo booleano 'rejeita_nulo' em {saida_json}")
    if j.get("zona") not in ZONAS:
        erro(f"ERRO: o analisador nao gravou 'zona' valida ({', '.join(sorted(ZONAS))}) em {saida_json}")
    return j


def relatar(rel, P, caminho):
    """Grava e imprime o relatório. Saída: 0 passou e válido; 1 reprovou; 3 passou, mas não é o exame válido."""
    rel["gerado_em_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    rel["valido_para_admissao"] = P["valido_para_admissao"]
    rel["parametros"] = {k: P[k] for k in ("alfa", "c_final", "n_nulos", "intervalo_nulo", "teto_estresse", "cenario_principal",
                                           "n_poder", "eps_poder_base", "min_cruzam_poder", "n_cobertura", "eps_cobertura",
                                           "max_fracasso_cobertura", "versao_config", "config_sha256")}
    rel["ruido"] = P["ruido"]
    rel["insumos_do_analisador"] = {"parametros_sha256": P["config_sha256"], "assinatura_simulada_round": P["rodada_simulada"],
                                    "origem_do_analisador": P["origem_analisador"], "origem_do_simulador": P["origem_simulador"]}
    if P["avisos"]:
        rel["avisos"] = P["avisos"]
    txt = json.dumps(rel, ensure_ascii=False, indent=2)
    if caminho:
        Path(caminho).parent.mkdir(parents=True, exist_ok=True)
        Path(caminho).write_text(txt + "\n", encoding="utf-8")
    print(txt)
    for av in P["avisos"]:
        print("AVISO: " + av, file=sys.stderr)
    sys.exit(1 if not rel["passou"] else (0 if P["valido_para_admissao"] else 3))


def caminho_no_repositorio(rel, onde):
    """A regra do validador e da abertura: relativo à raiz, sem '..', dentro dela e terminado em .py."""
    pp = PurePosixPath(rel) if isinstance(rel, str) else None
    if (pp is None or not rel or rel != rel.strip() or pp.is_absolute() or rel.startswith("~") or "\\" in rel
            or ".." in pp.parts or pp.suffix != ".py" or not (RAIZ / rel).resolve().is_relative_to(RAIZ)):
        erro(f"ERRO: {onde} = {rel!r}: tem de ser caminho relativo a raiz do repositorio, sem '..', dentro dele e terminado em .py")
    return RAIZ / rel


def preparar(a, P):
    """Carrega simulador e analisador (arquivos, nunca comandos). Se o arquivo de parâmetros traz
    arquivo_simulador ou arquivo_analisador, é esse que roda, e --simulador/--analisador são recusados;
    com o caminho null, o argumento só serve para depurar. Falha alto antes de rodar nada."""
    c = P["comandos"]
    arquivos = {}
    for nome in ("simulador", "analisador"):
        do_config, do_arg = c.get(f"arquivo_{nome}"), getattr(a, nome)
        if do_config is not None and do_arg is not None:
            erro(f"ERRO: o arquivo de parametros fixa exame_de_admissao_comandos.arquivo_{nome} ({do_config}); "
                 f"--{nome} na linha de comando e recusado (argumento livre). Rode sem --{nome}.")
        if do_config is not None:
            arquivos[nome] = caminho_no_repositorio(do_config, f"exame_de_admissao_comandos.arquivo_{nome}")
            P[f"origem_{nome}"] = f"exame_de_admissao_comandos.arquivo_{nome}"
        elif do_arg is not None:
            arquivos[nome] = do_arg
            P[f"origem_{nome}"] = f"--{nome} (depuracao: o arquivo de parametros nao fixa o caminho)"
        else:
            erro(f"ERRO: pre-requisito ausente: {nome} (nem --{nome} nem exame_de_admissao_comandos.arquivo_{nome})")
    arq_sim, arq_ana = arquivos["simulador"], arquivos["analisador"]
    for k in ("comando_simulador", "comando_analisador"):
        if c.get(k):
            P["avisos"].append(f"exame_de_admissao_comandos.{k} e ignorado: o exame monta a chamada "
                               "([python, -I, copia, argumentos posicionais]); so os arquivos contam")
    a.analisador = Programa("analisador", arq_ana, c.get("sha256_analisador"))
    a.simulador = Programa("simulador", arq_sim, c.get("sha256_simulador"))
    a.insumos = Insumos(P)
    P["rodada_simulada"] = a.insumos.rodada


def rodada_nula(a, P, cenario, d, rng):
    """N experimentos nulos num cenário; devolve rejeições e contagem por zona."""
    d.mkdir(parents=True, exist_ok=True)
    rej, zonas = 0, {z: 0 for z in sorted(ZONAS)}
    for i in range(P["n_nulos"]):
        dados, sj = d / f"{cenario}-{i:05d}.dat", d / f"{cenario}-{i:05d}.json"
        simular(a, rng.getrandbits(63), 0, dados, cenario, P)
        j = analisar(a.analisador, a.insumos, dados, sj)
        rej += j["rejeita_nulo"]
        zonas[j["zona"]] += 1
    return rej, zonas


def semente_mestra(a):
    return random.Random(a.semente_mestra if a.semente_mestra is not None else secrets.randbits(64))


def cmd_nulo(a, P):
    sha0 = a.analisador.sha
    cen = P["cenario_principal"]
    rej, zonas = rodada_nula(a, P, cen, Path(a.dir), semente_mestra(a))
    lo, hi = P["intervalo_nulo"]
    mudou = a.analisador.mudou()
    relatar({"exame": "nulo", "cenario": cen, "n_experimentos": P["n_nulos"], "alfa": P["alfa"],
             "rejeicoes": rej, "taxa_observada": rej / P["n_nulos"], "criterio": "intervalo bilateral 99%",
             "intervalo_aceito": [lo, hi], "zonas": zonas, "analisador_sha256": sha0, "simulador_sha256": a.simulador.sha,
             "analisador_mudou_no_meio": mudou, "passou": (lo <= rej <= hi) and not mudou}, P, a.relatorio)


def cmd_estresse(a, P):
    sha0 = a.analisador.sha
    rng = semente_mestra(a)
    lim = P["teto_estresse"]
    cenarios = list(P["cenarios_estresse"])
    if P["cenario_principal"] != P["cenario_referencia"]:
        cenarios.append(P["cenario_referencia"])  # o A_ideal roda como cenário nomeado, com o mesmo teto
    res = {}
    for c in cenarios:
        rej, zonas = rodada_nula(a, P, c, Path(a.dir) / c, rng)
        res[c] = {"rejeicoes": rej, "taxa_observada": rej / P["n_nulos"], "zonas": zonas, "passou": rej <= lim}
    mudou = a.analisador.mudou()
    relatar({"exame": "estresse", "n_experimentos_por_cenario": P["n_nulos"], "alfa": P["alfa"],
             "criterio": "teto unilateral (cauda de 0,5%)", "teto_aceito": lim, "cenarios": res,
             "analisador_sha256": sha0, "simulador_sha256": a.simulador.sha, "analisador_mudou_no_meio": mudou,
             "passou": all(r["passou"] for r in res.values()) and not mudou}, P, a.relatorio)


def rodada_cega(a, P, eps, n, d, dk):
    """Gera n conjuntos com eps e a.n_iscas nulos, com nomes opacos; analisa com a chave só na memória."""
    d.mkdir(parents=True, exist_ok=True)
    dk.mkdir(parents=True, exist_ok=True)
    if any(dk.iterdir()):
        erro("ERRO: o diretorio da chave nao esta vazio; use um diretorio novo para cada parte")
    try:
        dk.resolve().relative_to(d.resolve())
        erro("ERRO: o diretorio da chave nao pode ficar dentro do diretorio dos dados")
    except ValueError:
        pass
    itens = [True] * n + [False] * a.n_iscas
    random.SystemRandom().shuffle(itens)
    chave = {}
    for injetado in itens:
        nome = secrets.token_hex(8)
        chave[nome] = injetado
        simular(a, secrets.randbits(63), eps if injetado else 0, d / f"{nome}.dat", P["cenario_principal"], P)
    # A chave fica só na memória deste processo durante as análises (o analisador é outro processo, do mesmo
    # usuário, e leria um arquivo). Antes delas, no disco, só o SHA-256 da chave; o arquivo vem depois.
    chave_bytes = json.dumps(chave, sort_keys=True).encode("utf-8")
    sha_chave = hashlib.sha256(chave_bytes).hexdigest()
    (dk / "chave-exame.sha256").write_text(sha_chave + "\n", encoding="utf-8")
    resultados = {p.stem: analisar(a.analisador, a.insumos, p, d / f"{p.stem}.json") for p in sorted(d.glob("*.dat"))}
    arq_chave = dk / "chave-exame.json"
    fd = os.open(arq_chave, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(chave_bytes)
    inj = [resultados[k] for k, v in chave.items() if v]
    isc = [resultados[k] for k, v in chave.items() if not v]
    return inj, isc, sha_chave


def bloco_iscas(isc, alfa):
    if not isc:
        return {"n_iscas": 0}, True
    rej = sum(j["rejeita_nulo"] for j in isc)
    lim = teto(len(isc), alfa)
    return {"n_iscas": len(isc), "rejeicoes_nas_iscas": rej, "teto_iscas": lim}, rej <= lim


def cmd_poder(a, P):
    sha0 = a.analisador.sha
    kappa = P["kappa_poder"]
    eps = P["eps_poder_base"] * math.sqrt(max(1.0, kappa))
    inj, isc, sha_chave = rodada_cega(a, P, eps, P["n_poder"], Path(a.dir), Path(a.dir_chave))
    cruzaram = sum(j["rejeita_nulo"] for j in inj)
    iscas, ok_iscas = bloco_iscas(isc, P["alfa"])
    mudou = a.analisador.mudou()
    relatar({"exame": "poder", "eps_base": P["eps_poder_base"], "kappa_hat": kappa, "eps_injetado": eps,
             "n_injetados": len(inj), "cruzaram": cruzaram, "minimo": P["min_cruzam_poder"], **iscas,
             "analisador_sha256": sha0, "simulador_sha256": a.simulador.sha, "analisador_mudou_no_meio": mudou, "chave_sha256": sha_chave,
             "passou": cruzaram >= P["min_cruzam_poder"] and ok_iscas and not mudou}, P, a.relatorio)


def cmd_cobertura(a, P):
    sha0 = a.analisador.sha
    inj, isc, sha_chave = rodada_cega(a, P, P["eps_cobertura"], P["n_cobertura"], Path(a.dir), Path(a.dir_chave))
    em_fracasso = sum(j["zona"] == "Fracasso" for j in inj)
    zonas = {z: sum(j["zona"] == z for j in inj) for z in sorted(ZONAS)}
    iscas, ok_iscas = bloco_iscas(isc, P["alfa"])
    mudou = a.analisador.mudou()
    relatar({"exame": "cobertura do eps_sup", "eps_injetado": P["eps_cobertura"], "n_injetados": len(inj),
             "em_fracasso": em_fracasso, "maximo": P["max_fracasso_cobertura"], "zonas": zonas, **iscas,
             "analisador_sha256": sha0, "simulador_sha256": a.simulador.sha, "analisador_mudou_no_meio": mudou, "chave_sha256": sha_chave,
             "passou": em_fracasso <= P["max_fracasso_cobertura"] and ok_iscas and not mudou}, P, a.relatorio)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = {}
    for nome in ("nulo", "estresse", "poder", "cobertura"):
        s[nome] = sub.add_parser(nome)
        s[nome].add_argument("--config", default=str(CONFIG_PADRAO), help="arquivo de parametros (padrao: config/parametros-porteiro.json)")
        s[nome].add_argument("--simulador", help="arquivo Python do simulador (padrao: exame_de_admissao_comandos.arquivo_simulador)")
        s[nome].add_argument("--analisador", help="arquivo Python do analisador (padrao: exame_de_admissao_comandos.arquivo_analisador)")
        s[nome].add_argument("--dir", required=True)
        s[nome].add_argument("--relatorio")
    for nome in ("nulo", "estresse"):
        s[nome].add_argument("--semente-mestra", type=int)
    for nome in ("poder", "cobertura"):
        s[nome].add_argument("--n-iscas", type=int, default=0)
        s[nome].add_argument("--dir-chave", required=True)
    a = ap.parse_args()
    P = carregar_parametros(a.config)
    preparar(a, P)
    {"nulo": cmd_nulo, "estresse": cmd_estresse, "poder": cmd_poder, "cobertura": cmd_cobertura}[a.cmd](a, P)


if __name__ == "__main__":
    main()
