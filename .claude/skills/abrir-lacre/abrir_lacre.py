#!/usr/bin/env python3
"""Abertura única do lacre de um experimento (Plano Mestre §7.1 item 8).

Uso:
  abrir_lacre.py --manifesto ARQ [--assinatura ARQ] [--timeout-h H]

A raiz NÃO é argumento (rodada 6 da revisão da T-054): é sempre o repositório onde este script está
(.claude/skills/abrir-lacre/abrir_lacre.py -> três pastas acima). selos/, os arquivos do manifesto e
dir_resultado são sempre os dessa raiz. Para ensaiar noutra raiz, copie a skill para dentro dela.

O cegamento é a trava de tempo do drand (tlock): todo registro do ciclo está cifrado para a
rodada de liberação R_fim, e ninguém guarda chave. Não há semente, chave de injeção nem olhada
intermediária; tudo abre de uma vez, depois de R_fim.

Ordem fixa, sem flag para pular etapa:
  1. A cadeia de selos/LOG.jsonl é conferida inteira. O manifesto tem de ter um selo de tipo manifesto-lacre.
  2. Todo caminho do manifesto é relativo à raiz, sem '..' e dentro dela. Script de análise, parâmetros e
     pré-registro têm de bater com os hashes do manifesto.
  3. Um selo só conta se selos/<id>.json existir e for idêntico à linha do log, e se o recibo
     selos/<id>.json.ots existir. Este script NÃO verifica a atestação do recibo (horário do bloco do
     Bitcoin): só exige que ele exista e grava o SHA-256 dele em ABERTURA.json, para a conferência externa
     (script da cobertura de carimbo, T-156, e parecer do auditor-de-sinal).
  4. O arquivo de parâmetros usado tem de ter selo de tipo "parametros" com o SHA-256 dos bytes lidos, e o
     manifesto também, os dois com data_utc ANTES de calendario_datas.inicio_coleta_unix (do próprio arquivo).
  5. O analisador é o que o arquivo de parâmetros fixa (exame_de_admissao_comandos.arquivo_analisador e
     sha256_analisador), e o manifesto aponta para ele com o mesmo hash.
  6. Os quatro relatórios do exame de admissão (nulo, estresse, poder, cobertura) têm de estar selados como
     tipo "relatorio" antes do início da coleta, com config_sha256 = SHA-256 dos parâmetros, analisador_sha256
     = sha256_analisador, simulador_sha256 = sha256_simulador, passou e valido_para_admissao verdadeiros.
  7. O bloco `trava_de_tempo` do arquivo de parâmetros dá a cadeia, a gênese, o período e R_fim.
     Antes do horário de R_fim a abertura é recusada.
  8. A assinatura de R_fim (JSON do drand: round, signature, randomness) vem de --assinatura ou é
     baixada da API pública do drand. Tem de ser da rodada R_fim e ter randomness = SHA-256(signature).
     A verificação BLS e a decifragem ficam no analisador congelado (implementação da T-156).
  9. dir_resultado não pode ter nada antes da abertura (nada plantado). A marca de abertura é criada de
     forma atômica (O_EXCL); se já existir, a abertura é recusada. Ela é criada ANTES de rodar a análise:
     abertura que falhar no meio também conta como feita.
 10. O analisador roda uma única vez, no contrato fixo (chamada_analisador do arquivo de parâmetros):
     [python, "-I", cópia-do-analisador, cópia-dos-parametros, cópia-da-assinatura, cópia-dos-dados, saida_json],
     sem shell, com ambiente mínimo (só PATH e LANG) e cópias somente-leitura dos bytes conferidos,
     re-hasheadas antes de rodar. A saida_json tem de trazer "rejeita_nulo" (booleano) e "zona".
Toda recusa acontece antes da marca e não consome o lacre, salvo a de "já aberto".
Cada arquivo congelado é lido uma vez: o hash conferido e os bytes usados são os mesmos.
"""
import argparse, hashlib, json, os, re, subprocess, sys, tempfile, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

RAIZ = Path(__file__).resolve().parents[3]  # .claude/skills/abrir-lacre/abrir_lacre.py -> raiz; fixa, sem argumento
CAMPOS = ["experimento", "log", "script_analise", "sha256_script_analise", "parametros", "sha256_parametros",
          "preregistro", "sha256_preregistro", "dir_resultado"]
CAMPOS_TRAVA = ["cadeia", "genese_unix", "periodo_s", "rodada_liberacao"]
TIPO_MANIFESTO = "manifesto-lacre"
TIPO_PARAMETROS = "parametros"
TIPO_RELATORIO = "relatorio"
EXAMES = ("nulo", "estresse", "poder", "cobertura do eps_sup")  # campo "exame" dos relatórios do exame.py
ZONAS = {"Sucesso", "Fracasso", "Inconclusivo", "Invalido"}
ZERO = "0" * 64
API_DRAND = "https://api.drand.sh/{cadeia}/public/{rodada}"
ENV_MINIMO = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "LANG": os.environ.get("LANG", "C.UTF-8")}  # o mesmo do exame
CONTRATO = "python -I <copia-do-analisador> <copia-dos-parametros> <copia-da-assinatura> <copia-dos-dados> <saida_json>"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def hex64(v):
    return isinstance(v, str) and len(v) == 64 and all(c in "0123456789abcdef" for c in v.lower())


def recusar(msg):
    print(json.dumps({"aberto": False, "recusado": msg}, ensure_ascii=False, indent=2))
    sys.exit(2)


def utc(ts):
    return datetime.fromtimestamp(ts, timezone.utc).isoformat(timespec="seconds")


def no_repositorio(rel, campo, sufixo=None):
    """Caminho relativo à raiz, sem '..', dentro dela (e com o sufixo, se dado). A mesma regra do validador e do exame."""
    pp = PurePosixPath(rel) if isinstance(rel, str) else None
    if (pp is None or not rel or rel != rel.strip() or pp.is_absolute() or rel.startswith("~") or "\\" in rel
            or ".." in pp.parts or (sufixo and pp.suffix != sufixo) or not (RAIZ / rel).resolve().is_relative_to(RAIZ)):
        recusar(f"{campo} = {rel!r}: tem de ser caminho relativo a raiz do repositorio, sem '..', dentro dela"
                + (f" e terminado em {sufixo}" if sufixo else ""))
    return RAIZ / rel


def ler_cadeia_de_selos():
    """Lê selos/LOG.jsonl e confere a cadeia inteira (cada 'anterior' = SHA-256 da linha anterior).
    Devolve a lista de registros, ou recusa. Log ausente = lista vazia."""
    log = RAIZ / "selos" / "LOG.jsonl"
    if not log.exists():
        return []
    regs, anterior = [], ZERO
    for n, linha in enumerate(log.read_bytes().splitlines(), 1):
        try:
            r = json.loads(linha)
        except ValueError:
            recusar(f"selos/LOG.jsonl: linha {n} nao e JSON; a cadeia de selos nao pode ser usada")
        if not isinstance(r, dict) or r.get("anterior") != anterior:
            recusar(f"selos/LOG.jsonl: cadeia quebrada na linha {n} (campo 'anterior' nao confere)")
        anterior = sha_bytes(linha)
        regs.append(r)
    return regs


def recibo_do_selo(r):
    """SHA-256 do recibo OpenTimestamps do selo, se selos/<id>.json existir e for idêntico à linha do log e se
    selos/<id>.json.ots existir; senão None. A atestação do recibo NÃO é verificada aqui (T-156 e auditor)."""
    sid = r.get("id")
    if not isinstance(sid, str) or not re.fullmatch(r"[0-9A-Za-z-]+", sid):
        return None
    reg, ots = RAIZ / "selos" / f"{sid}.json", RAIZ / "selos" / f"{sid}.json.ots"
    try:
        if json.loads(reg.read_bytes()) != r:
            return None
    except (OSError, ValueError):
        return None
    return sha(ots) if ots.is_file() else None


def momento(r):
    try:
        dt = datetime.fromisoformat(r["data_utc"])
        assert dt.tzinfo is not None
        return dt.timestamp()
    except (KeyError, ValueError, TypeError, AssertionError):
        return None


def selos_validos(selos, tipo, sha256):
    """[(t, registro, sha do recibo)] dos selos do tipo com esse SHA-256 e registro e recibo presentes; e quantos
    selos com esse tipo e hash foram ignorados por falta de registro idêntico ou de recibo."""
    ok, sem = [], 0
    for r in selos:
        if r.get("tipo") == tipo and str(r.get("sha256", "")).lower() == sha256:
            t, rec = momento(r), recibo_do_selo(r)
            if t is None or rec is None:
                sem += 1
            else:
                ok.append((t, r, rec))
    return ok, sem


def relatorios_do_exame(selos, inicio, par_sha, sha_ana, sha_sim):
    """{exame: id do selo} dos relatórios válidos: tipo relatorio, selado antes do início, registro e recibo
    presentes, arquivo no repositório com o SHA-256 do selo, e o conteúdo amarrado a estes parâmetros e analisador."""
    achados, motivos = {}, []
    for r in selos:
        if r.get("tipo") != TIPO_RELATORIO:
            continue
        t = momento(r)
        if t is None or t >= inicio or recibo_do_selo(r) is None or not r.get("arquivo_no_repositorio"):
            continue
        p = RAIZ / str(r.get("arquivo", ""))
        try:
            b = p.read_bytes()
            j = json.loads(b)
        except (OSError, ValueError):
            continue
        if sha_bytes(b) != r.get("sha256") or not isinstance(j, dict) or j.get("exame") not in EXAMES:
            continue
        par = j.get("parametros") if isinstance(j.get("parametros"), dict) else {}
        confere = {"config_sha256": par.get("config_sha256") == par_sha, "analisador_sha256": j.get("analisador_sha256") == sha_ana,
                   "simulador_sha256": j.get("simulador_sha256") == sha_sim, "passou": j.get("passou") is True,
                   "valido_para_admissao": j.get("valido_para_admissao") is True}
        if all(confere.values()):
            achados.setdefault(j["exame"], r.get("id"))
        elif confere["config_sha256"] or confere["analisador_sha256"]:  # só os que parecem deste experimento
            motivos.append(f"{r.get('arquivo')}: " + ", ".join(k for k, v in confere.items() if not v))
    return achados, motivos


def main():
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("--manifesto", required=True)
    ap.add_argument("--assinatura", help="JSON da rodada R_fim já baixado; sem ele, baixa da API do drand")
    ap.add_argument("--timeout-h", type=float, default=6.0)
    a = ap.parse_args()

    # 1. cadeia de selos; manifesto selado (lido uma vez)
    man_p = Path(a.manifesto)
    if not man_p.is_file():
        recusar(f"manifesto nao encontrado: {a.manifesto}")
    man_bytes = man_p.read_bytes()
    man_sha = sha_bytes(man_bytes)
    selos = ler_cadeia_de_selos()
    sel_man, sem_man = selos_validos(selos, TIPO_MANIFESTO, man_sha)
    if not sel_man:
        if sem_man:
            recusar("o selo do manifesto nao tem selos/<id>.json identico a linha do log ou nao tem o recibo selos/<id>.json.ots")
        recusar("o manifesto nao esta selado (rode /selar <manifesto> --tipo manifesto-lacre antes da coleta)")
    t_man, selo_man, ots_man = min(sel_man, key=lambda x: x[0])
    try:
        man = json.loads(man_bytes)
        assert isinstance(man, dict)
    except (ValueError, AssertionError):
        recusar("o manifesto nao e um JSON objeto")
    faltam = [c for c in CAMPOS if c not in man]
    if faltam:
        recusar(f"manifesto sem os campos: {', '.join(faltam)}")
    if "comando" in man:
        recusar("o manifesto traz 'comando', que a abertura nao aceita: o contrato do analisador e fixo "
                f"({CONTRATO}) e nao vem do manifesto")

    # 2. caminhos no repositório; arquivos congelados lidos uma vez (hash e bytes usados são os mesmos)
    caminhos = {"script_analise": no_repositorio(man["script_analise"], "script_analise", ".py"),
                "parametros": no_repositorio(man["parametros"], "parametros"),
                "preregistro": no_repositorio(man["preregistro"], "preregistro"),
                "log": no_repositorio(man["log"], "log"),
                "dir_resultado": no_repositorio(man["dir_resultado"], "dir_resultado")}
    conteudo = {}
    for chave in ["script_analise", "parametros", "preregistro"]:
        p = caminhos[chave]
        if not p.is_file():
            recusar(f"{chave} nao encontrado: {man[chave]}")
        conteudo[chave] = p.read_bytes()
        if sha_bytes(conteudo[chave]) != str(man[f"sha256_{chave}"]).lower():
            recusar(f"{chave} foi ALTERADO depois do selo: {man[chave]}")
    if not caminhos["log"].is_file():
        recusar(f"log de dados nao encontrado: {man['log']}")
    dados_bytes = caminhos["log"].read_bytes()
    par_sha = sha_bytes(conteudo["parametros"])
    try:
        par = json.loads(conteudo["parametros"])
        assert isinstance(par, dict)
    except (ValueError, AssertionError):
        recusar("o arquivo de parametros nao e um JSON objeto")

    # 3-4. selo de parametros (mesmo hash, registro e recibo) e do manifesto, anteriores ao inicio da coleta
    try:
        inicio = par["calendario_datas"]["inicio_coleta_unix"]
    except (KeyError, TypeError):
        inicio = None
    if isinstance(inicio, bool) or not isinstance(inicio, int):
        recusar("o arquivo de parametros nao tem calendario_datas.inicio_coleta_unix preenchido (inteiro)")
    sel_par, sem_par = selos_validos(selos, TIPO_PARAMETROS, par_sha)
    if not sel_par:
        if sem_par:
            recusar("o selo de tipo 'parametros' do arquivo usado nao tem selos/<id>.json identico a linha do log "
                    "ou nao tem o recibo selos/<id>.json.ots")
        recusar("nao ha selo de tipo 'parametros' em selos/LOG.jsonl com o SHA-256 do arquivo de parametros usado "
                f"({man['parametros']}): sele-o com /selar --tipo parametros antes da coleta")
    t_selo, selo_par, ots_par = min(sel_par, key=lambda x: x[0])
    if t_selo >= inicio:
        recusar(f"o selo de parametros ({utc(t_selo)}) nao e anterior ao inicio da coleta ({utc(inicio)})")
    if t_man >= inicio:
        recusar(f"o selo do manifesto ({utc(t_man)}) nao e anterior ao inicio da coleta ({utc(inicio)})")

    # 5. analisador: o que o arquivo de parametros fixa, com o mesmo hash do manifesto
    cmds = par.get("exame_de_admissao_comandos")
    cmds = cmds if isinstance(cmds, dict) else {}
    arq_ana, sha_ana, sha_sim = cmds.get("arquivo_analisador"), cmds.get("sha256_analisador"), cmds.get("sha256_simulador")
    if not hex64(sha_ana) or not hex64(sha_sim):
        recusar("os parametros nao fixam o analisador e o simulador (exame_de_admissao_comandos.arquivo_analisador, "
                "sha256_analisador e sha256_simulador)")
    if no_repositorio(arq_ana, "exame_de_admissao_comandos.arquivo_analisador", ".py").resolve() != caminhos["script_analise"].resolve():
        recusar(f"o script_analise do manifesto ({man['script_analise']}) nao e o analisador fixado nos parametros ({arq_ana})")
    if sha_bytes(conteudo["script_analise"]) != sha_ana.lower():
        recusar("o analisador tem SHA-256 diferente do fixado nos parametros (sha256_analisador)")

    # 6. relatórios do exame de admissão, amarrados a estes parâmetros e a este analisador
    achados, motivos = relatorios_do_exame(selos, inicio, par_sha, sha_ana.lower(), sha_sim.lower())
    faltam = [e for e in EXAMES if e not in achados]
    if faltam:
        recusar("faltam relatorios do exame de admissao selados (tipo relatorio, antes do inicio da coleta, com registro e recibo) "
                f"e amarrados a estes parametros e a este analisador: {', '.join(faltam)}"
                + (f". Relatorios que nao conferem: {'; '.join(motivos[:6])}" if motivos else ""))

    # 7. trava de tempo, lida do arquivo de parametros (fonte unica; mesmos bytes ja hasheados)
    try:
        trava = par["trava_de_tempo"]
        faltam = [c for c in CAMPOS_TRAVA if c not in trava]
        if faltam:
            recusar(f"bloco trava_de_tempo dos parametros sem: {', '.join(faltam)}")
        r_fim, genese, periodo = int(trava["rodada_liberacao"]), int(trava["genese_unix"]), int(trava["periodo_s"])
    except (KeyError, ValueError, TypeError):
        recusar("o arquivo de parametros nao tem o bloco trava_de_tempo valido (cadeia, genese_unix, periodo_s, rodada_liberacao)")
    horario_fim = genese + (r_fim - 1) * periodo
    if time.time() < horario_fim:
        recusar(f"a rodada de liberacao R_fim={r_fim} ainda nao saiu (horario {utc(horario_fim)}). "
                "Nada abre antes de R_fim: a F1 nao tem olhada intermediaria.")

    # 8. assinatura de R_fim
    if a.assinatura:
        if not Path(a.assinatura).is_file():
            recusar("arquivo da assinatura de R_fim nao encontrado")
        bruto = Path(a.assinatura).read_bytes()
        origem = "arquivo"
    else:
        url = API_DRAND.format(cadeia=trava["cadeia"], rodada=r_fim)
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                bruto = resp.read()
        except Exception as e:
            recusar(f"nao consegui baixar a assinatura de R_fim ({url}): {e}")
        origem = url
    try:
        beacon = json.loads(bruto)
        rodada_ok = int(beacon["round"]) == r_fim
        rand_ok = hashlib.sha256(bytes.fromhex(beacon["signature"])).hexdigest() == beacon["randomness"].lower()
    except (KeyError, ValueError, TypeError, AttributeError):
        recusar("a assinatura de R_fim nao e um JSON do drand com round, signature e randomness")
    if not rodada_ok:
        recusar(f"a assinatura entregue e da rodada {beacon['round']}, nao de R_fim={r_fim}")
    if not rand_ok:
        recusar("a assinatura de R_fim nao confere: randomness diferente de SHA-256(signature)")

    # 9. dir_resultado sem nada plantado; marca de abertura atomica
    dir_res = caminhos["dir_resultado"]
    marca = dir_res / "ABERTURA.json"
    if marca.exists():
        try:
            anterior = json.loads(marca.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            anterior = {}
        recusar(f"este lacre ja foi aberto em {anterior.get('aberto_em_utc')}. A abertura e unica.")
    if dir_res.exists() and (not dir_res.is_dir() or any(dir_res.iterdir())):
        recusar(f"dir_resultado ({man['dir_resultado']}) ja tem arquivos antes da abertura; nada pode estar plantado ali. "
                "Use uma pasta nova ou vazia (o lacre continua fechado).")
    arq_ass = dir_res / f"assinatura-R{r_fim}.json"
    saida_json = dir_res / "resultado.json"
    dir_res.mkdir(parents=True, exist_ok=True)
    agora = datetime.now(timezone.utc).isoformat(timespec="seconds")
    registro = {"experimento": man["experimento"], "aberto_em_utc": agora,
                "manifesto_sha256": man_sha, "selo_manifesto_id": selo_man.get("id"), "manifesto_selado_em": utc(t_man),
                "manifesto_ots_sha256": ots_man,
                "log_sha256_na_abertura": sha_bytes(dados_bytes),
                "parametros_sha256": par_sha, "selo_parametros_id": selo_par.get("id"),
                "selo_parametros_em": utc(t_selo), "parametros_ots_sha256": ots_par, "inicio_coleta_unix": inicio,
                "atestacao_ots": "NAO verificada por este script: conferir os recibos (horario do bloco + folga < inicio da coleta) "
                                 "no script da cobertura de carimbo (T-156) e no parecer do auditor-de-sinal",
                "analisador_sha256": sha_ana.lower(), "simulador_sha256": sha_sim.lower(),
                "relatorios_exame_selos": {e: achados[e] for e in EXAMES},
                "contrato_do_analisador": CONTRATO + " (env so PATH e LANG)",
                "cadeia_drand": trava["cadeia"],
                "rodada_liberacao": r_fim, "horario_rodada_liberacao_utc": utc(horario_fim),
                "assinatura_origem": origem, "assinatura_sha256": sha_bytes(bruto),
                "estado": "em execucao"}
    try:
        fd = os.open(marca, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    except FileExistsError:
        recusar("este lacre ja foi aberto (marca criada agora por outra abertura). A abertura e unica.")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False, indent=2) + "\n")
    arq_ass.write_bytes(bruto)

    # 10. analisador congelado, uma vez, no contrato fixo, sobre cópias somente-leitura dos bytes conferidos
    with tempfile.TemporaryDirectory(prefix="abrir-lacre-") as d:
        copias = {"analisador": (Path(d) / "analisador.py", conteudo["script_analise"]),
                  "parametros": (Path(d) / "parametros.json", conteudo["parametros"]),
                  "assinatura": (Path(d) / "assinatura.json", bruto),
                  "dados": (Path(d) / "dados.jsonl", dados_bytes)}
        for c, b in copias.values():
            c.write_bytes(b)
            c.chmod(0o400)
        if any(c.read_bytes() != b for c, b in copias.values()):
            codigo, out, err = "copia_alterada", "", "uma copia mudou entre a gravacao e a execucao"
        else:
            cmd = [sys.executable, "-I", *(str(copias[k][0]) for k in ("analisador", "parametros", "assinatura", "dados")),
                   str(saida_json)]
            try:
                r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, env=ENV_MINIMO, timeout=a.timeout_h * 3600)
                codigo, out, err = r.returncode, r.stdout, r.stderr
            except subprocess.TimeoutExpired:
                codigo, out, err = "timeout", "", "tempo esgotado"
    (dir_res / "stdout.txt").write_text(out, encoding="utf-8")
    (dir_res / "stderr.txt").write_text(err, encoding="utf-8")
    try:
        res = json.loads(saida_json.read_text(encoding="utf-8"))
        conforme = isinstance(res, dict) and isinstance(res.get("rejeita_nulo"), bool) and res.get("zona") in ZONAS
    except (OSError, ValueError):
        conforme = False
    saidas = {p.name: sha(p) for p in sorted(dir_res.iterdir())
              if p.is_file() and p.name not in ("ABERTURA.json", "ABERTURA-FIM.json")}
    fim = {"experimento": man["experimento"], "terminou_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "codigo_de_saida": codigo, "saida_conforme_contrato": conforme, "saidas_sha256": saidas,
           "proximo_passo": "parecer do auditor-de-sinal (/controle-de-qualidade), com a atestacao dos recibos OTS, "
                            "e /selar dos arquivos de resultado"}
    (dir_res / "ABERTURA-FIM.json").write_text(json.dumps(fim, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"aberto": True, "dir_resultado": man["dir_resultado"], **fim}, ensure_ascii=False, indent=2))
    sys.exit(0 if codigo == 0 and conforme else 1)


if __name__ == "__main__":
    main()
