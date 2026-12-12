#!/usr/bin/env python3
"""Ensaio da /abrir-lacre com dados simulados (T-070), no desenho da trava de tempo (§7.1) e do contrato fixo do analisador.

Monta um projeto descartável num diretório temporário (com espaço e colchete no caminho). A raiz não é argumento do
abrir_lacre.py nem do selar.py: cada um usa a raiz onde está. Por isso o ensaio copia as duas skills para dentro da raiz
temporária (.claude/skills/...) e roda essas cópias. Os selos são feitos pelo selar.py de verdade, com --sem-ots; o recibo
OpenTimestamps é simulado (um arquivo selos/<id>.json.ots), porque a abertura só exige que ele exista. O validador de
parâmetros da raiz temporária é um programa de teste que aprova (o validador real é testado em teste_selar.py e config/).
Casos (a cada recusa o lacre continua fechado: sem ABERTURA.json):
  1. manifesto não selado -> recusa;
  2. assinatura de outra rodada -> recusa;
  3. assinatura corrompida (randomness diferente de SHA-256(signature)) -> recusa;
  4. antes do horário de R_fim -> recusa;
  5. primeira abertura válida -> o analisador roda uma vez, com `python -I`, ambiente mínimo (uma variável do ambiente de
     quem dispara não chega), quatro argumentos posicionais com cópias somente-leitura dos bytes conferidos (parâmetros,
     assinatura de R_fim, dados) e saida_json; ABERTURA.json traz os selos, os SHA-256 dos recibos e os relatórios do exame;
  6. segunda abertura -> recusa ("já foi aberto");
  7. script alterado depois do selo -> recusa;
  8. abertura sem selo de parâmetros -> recusa;
  9. selo de parâmetros com hash diferente (parâmetros mudaram depois do selo, manifesto refeito) -> recusa;
 10. selo de parâmetros depois do início da coleta -> recusa;
 11. analisador com hash diferente do fixado nos parâmetros -> recusa;
 12. manifesto com `comando` livre -> recusa;
 13. cadeia do log de selos quebrada -> recusa;
 14. script_analise do manifesto diferente do arquivo_analisador dos parâmetros (mesmo conteúdo) -> recusa;
 15. parâmetros sem inicio_coleta_unix -> recusa;
 16. selo de parâmetros forjado à mão (linha encadeada no LOG, sem selos/<id>.json) -> recusa;
 17. selo de parâmetros sem o recibo .ots -> recusa;
 18. relatórios do exame: ausentes, com config_sha256 de outro arquivo de parâmetros, ou com passou = false -> recusa;
 19. dir_resultado com arquivos plantados antes da abertura (assinatura de outra rodada e resultado Sucesso) -> recusa;
 20. manifesto selado depois do início da coleta -> recusa;
 21. --raiz não existe mais -> erro de uso;
 22. caminho do manifesto com '..' -> recusa.
A assinatura é fabricada: a verificação BLS fica no analisador congelado (T-156), não neste script. A atestação dos
recibos OTS também não é verificada pela abertura (só a presença); ver o SKILL.md.
Nada é gravado em selos/ do repositório real. Sai com 0 se tudo passar.
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ABRIR_REAL = AQUI / "abrir_lacre.py"
SELAR_REAL = AQUI.parent / "selar" / "selar.py"
ABRIR_REL = Path(".claude") / "skills" / "abrir-lacre" / "abrir_lacre.py"
SELAR_REL = Path(".claude") / "skills" / "selar" / "selar.py"
GENESE, PERIODO = 1692803367, 3
CADEIA = "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971"
VALIDADOR_TESTE = "import sys\nsys.exit(0)\n"
EXAMES = ("nulo", "estresse", "poder", "cobertura do eps_sup")
ANALISADOR = (
    "import sys, json, os, hashlib, pathlib\n"
    "par, ass, dados, saida = sys.argv[1:5]\n"
    "b = json.loads(pathlib.Path(ass).read_text())\n"
    "n = len(pathlib.Path(dados).read_text().splitlines())\n"
    "so_leitura = not any(os.access(x, os.W_OK) for x in (par, ass, dados, __file__))\n"
    "pathlib.Path(saida).write_text(json.dumps({'ciclos': n, 'round': b['round'], 'isolado': sys.flags.isolated,\n"
    "    'argc': len(sys.argv), 'arquivo': __file__, 'dados': dados, 'par_sha': hashlib.sha256(open(par, 'rb').read()).hexdigest(),\n"
    "    'env': sorted(os.environ), 'so_leitura': so_leitura, 'rejeita_nulo': False, 'zona': 'Inconclusivo'}))\n")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rodar(args, raiz, env):
    return subprocess.run([sys.executable, *map(str, args)], cwd=raiz, capture_output=True, text=True, env=env)


def beacon(arq, rodada, corromper=False):
    sig = os.urandom(48)
    rand = hashlib.sha256(sig).hexdigest()
    if corromper:
        rand = hashlib.sha256(sig + b"x").hexdigest()
    arq.write_text(json.dumps({"round": rodada, "randomness": rand, "signature": sig.hex()}), encoding="utf-8")
    return arq


def selar(raiz, env, arq, tipo, ots=True):
    """Sela com o selar.py copiado para a raiz (--sem-ots) e, com ots=True, simula o recibo selos/<id>.json.ots."""
    r = rodar([raiz / SELAR_REL, "selar", arq, "--tipo", tipo, "--sem-ots"], raiz, env)
    assert r.returncode == 0, r.stderr
    sid = json.loads(r.stdout)["selados"][0]["id"]
    if ots:
        (raiz / "selos" / f"{sid}.json.ots").write_bytes(b"recibo OpenTimestamps simulado")
    return sid


def forjar_linha(raiz, tipo, sha256, data_utc):
    """Acrescenta à mão uma linha encadeada no LOG (sem selos/<id>.json): o ataque do parecer da rodada 6."""
    log = raiz / "selos" / "LOG.jsonl"
    log.parent.mkdir(exist_ok=True)
    linhas = log.read_bytes().splitlines() if log.exists() else []
    anterior = hashlib.sha256(linhas[-1]).hexdigest() if linhas else "0" * 64
    reg = {"id": "20261201T000000000000Z-forjado", "data_utc": data_utc, "tipo": tipo, "rotulo": "", "arquivo": "x",
           "arquivo_no_repositorio": True, "bytes": 1, "sha256": sha256, "compromisso_sha256_nonce_mais_conteudo": "0" * 64,
           "nonce_id": "x", "anterior": anterior}
    with open(log, "ab") as f:
        f.write(json.dumps(reg, ensure_ascii=False, sort_keys=True).encode("utf-8") + b"\n")


def montar(raiz, env, nome, r_fim, inicio=None, selar_param=True, selar_manifesto=True, sha_analisador=None,
           mexer_param_antes_do_manifesto=False, mexer_analisador_antes_do_manifesto=False, comando_livre=False,
           arquivo_analisador=None, sem_inicio=False, forjar_param=False, ots_param=True, relatorios=True,
           mexer_relatorio=None, esperar_ate=None, log_rel=None):
    (raiz / "exp").mkdir(exist_ok=True)
    script = raiz / "exp" / f"analise-{nome}.py"
    script.write_text(ANALISADOR, encoding="utf-8")
    sim = raiz / "exp" / f"sim-{nome}.py"
    sim.write_text("# simulador de teste\n", encoding="utf-8")
    inicio = int(time.time()) + 3600 if inicio is None else inicio
    param = raiz / "exp" / f"param-{nome}.json"
    corpo = {"_sobre": {"experimento": f"teste {nome}"}, "alfa": 0.005,
             "calendario_datas": {} if sem_inicio else {"inicio_coleta_unix": inicio},
             "trava_de_tempo": {"cadeia": CADEIA, "genese_unix": GENESE, "periodo_s": PERIODO, "rodada_liberacao": r_fim},
             "exame_de_admissao_comandos": {"arquivo_analisador": arquivo_analisador or f"exp/analise-{nome}.py",
                                            "sha256_analisador": sha_analisador or sha(script),
                                            "arquivo_simulador": f"exp/sim-{nome}.py", "sha256_simulador": sha(sim)}}
    param.write_text(json.dumps(corpo), encoding="utf-8")
    (raiz / "exp" / f"prereg-{nome}.md").write_text("pre-registro simulado", encoding="utf-8")
    (raiz / "exp" / f"log-{nome}.jsonl").write_text('{"ciclo":1}\n{"ciclo":2}\n', encoding="utf-8")
    if selar_param:
        selar(raiz, env, param, "parametros", ots=ots_param)
    if forjar_param:
        forjar_linha(raiz, "parametros", sha(param), "2026-12-01T00:00:00+00:00")
    if relatorios:
        for i, ex in enumerate(EXAMES):
            rel = {"exame": ex, "passou": True, "valido_para_admissao": True, "analisador_sha256": sha(script),
                   "simulador_sha256": sha(sim), "parametros": {"config_sha256": sha(param)}}
            if mexer_relatorio and mexer_relatorio[0] == ex:
                mexer_relatorio[1](rel)
            rp = raiz / "exp" / f"exame-{nome}-{i}.json"
            rp.write_text(json.dumps(rel, indent=2), encoding="utf-8")
            selar(raiz, env, rp, "relatorio")
    if mexer_param_antes_do_manifesto:
        corpo["alfa"] = 0.05
        param.write_text(json.dumps(corpo), encoding="utf-8")
    if mexer_analisador_antes_do_manifesto:
        script.write_text(ANALISADOR + "\n# mexida antes do manifesto\n", encoding="utf-8")
    man = {"experimento": nome, "log": log_rel or f"exp/log-{nome}.jsonl",
           "script_analise": f"exp/analise-{nome}.py", "sha256_script_analise": sha(script),
           "parametros": f"exp/param-{nome}.json", "sha256_parametros": sha(param),
           "preregistro": f"exp/prereg-{nome}.md", "sha256_preregistro": sha(raiz / "exp" / f"prereg-{nome}.md"),
           "dir_resultado": f"resultados/{nome}"}
    if comando_livre:
        man["comando"] = ["python3", "{script}"]
    mp = raiz / "exp" / f"manifesto-{nome}.json"
    mp.write_text(json.dumps(man, indent=2), encoding="utf-8")
    if esperar_ate is not None:
        while time.time() <= esperar_ate + 1:
            time.sleep(0.2)
    if selar_manifesto:
        selar(raiz, env, mp, "manifesto-lacre")
    return mp, script


def main():
    falhas, total = [], 0

    def conferir(ok, msg):
        nonlocal total
        total += 1
        if not ok:
            falhas.append(msg)

    r_passada = 1000
    r_futura = int((time.time() - GENESE) / PERIODO) + 1 + 10 ** 6
    with tempfile.TemporaryDirectory() as d:
        raiz = Path(d) / "projeto com espaco [00]"
        fora = Path(d) / "baixados"
        raiz.mkdir()
        fora.mkdir()
        (raiz / "CLAUDE.md").write_text("teste")
        (raiz / "config").mkdir()
        (raiz / "config" / "validar_parametros.py").write_text(VALIDADOR_TESTE)
        for origem, rel in ((ABRIR_REAL, ABRIR_REL), (SELAR_REAL, SELAR_REL)):
            (raiz / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(origem, raiz / rel)
        env = dict(os.environ, SELAR_DIR_NONCE=str(Path(d) / "nonces"), ATAQUE_ENV="1")
        boa = beacon(fora / "r-fim.json", r_passada)

        def abrir(mp, ass=boa):
            return rodar([raiz / ABRIR_REL, "--manifesto", mp, "--assinatura", ass], raiz, env)

        def fechado(nome):
            return not (raiz / "resultados" / nome / "ABERTURA.json").exists()

        def recusou(r, trecho, nome, caso):
            conferir(r.returncode == 2 and trecho in r.stdout, f"{caso}: esperava recusa com '{trecho}', veio {r.returncode}: {r.stdout[-300:]} {r.stderr[-200:]}")
            conferir(fechado(nome), f"{caso}: a recusa consumiu o lacre")

        # 1 a 3, 5, 6: experimento exp1 (manifesto selado so no passo 2)
        mp, _ = montar(raiz, env, "exp1", r_passada, selar_manifesto=False)
        recusou(abrir(mp), "nao esta selado", "exp1", "1")
        selar(raiz, env, mp, "manifesto-lacre")
        recusou(abrir(mp, beacon(fora / "outra.json", r_passada + 1)), "nao de R_fim", "exp1", "2")
        recusou(abrir(mp, beacon(fora / "corrompida.json", r_passada, corromper=True)), "nao confere", "exp1", "3")

        mp4, _ = montar(raiz, env, "exp4", r_futura)
        recusou(abrir(mp4, beacon(fora / "futura.json", r_futura)), "ainda nao saiu", "exp4", "4")

        r = abrir(mp)
        res = raiz / "resultados" / "exp1" / "resultado.json"
        ab = raiz / "resultados" / "exp1" / "ABERTURA.json"
        if r.returncode != 0 or not res.exists():
            conferir(False, f"5: primeira abertura falhou: {r.stdout[-400:]} {r.stderr[-300:]}")
        else:
            out, abj = json.loads(res.read_text()), json.loads(ab.read_text())
            fim = json.loads(r.stdout)
            conferir(out.get("round") == r_passada, "5: o analisador nao recebeu a assinatura de R_fim como argumento")
            conferir(out.get("par_sha") == sha(raiz / "exp" / "param-exp1.json"), "5: o analisador nao recebeu os bytes conferidos dos parametros")
            conferir(out.get("isolado") == 1, "5: o analisador nao rodou com python -I")
            conferir(out.get("argc") == 5, f"5: contrato posicional violado (argc={out.get('argc')})")
            conferir(out.get("ciclos") == 2, "5: o analisador nao leu os dados")
            conferir(set(out.get("env", [])) - {"__CF_USER_TEXT_ENCODING"} <= {"PATH", "LANG"} and "ATAQUE_ENV" not in out.get("env", []),
                     f"5: o analisador herdou o ambiente de quem disparou: {out.get('env')}")
            conferir(out.get("so_leitura") is True, "5: as copias entregues ao analisador nao sao somente-leitura")
            conferir(Path(out["arquivo"]).resolve() != (raiz / "exp" / "analise-exp1.py").resolve(), "5: rodou o original, nao a copia")
            conferir(Path(out["dados"]).resolve() != (raiz / "exp" / "log-exp1.jsonl").resolve(), "5: leu o log original, nao a copia")
            conferir(abj.get("analisador_sha256") == sha(raiz / "exp" / "analise-exp1.py")
                     and abj.get("parametros_sha256") == sha(raiz / "exp" / "param-exp1.json")
                     and abj.get("selo_parametros_id") and abj.get("parametros_ots_sha256") and abj.get("manifesto_ots_sha256")
                     and set(abj.get("relatorios_exame_selos", {})) == set(EXAMES),
                     "5: ABERTURA.json sem os selos, os recibos, os relatorios do exame e os hashes")
            conferir(fim.get("saida_conforme_contrato") is True, "5: saida conforme o contrato nao registrada")
        r = abrir(mp)
        conferir(r.returncode == 2 and "ja foi aberto" in r.stdout, "6: aceitou segunda abertura")

        mp2, script2 = montar(raiz, env, "exp2", r_passada)
        script2.write_text(script2.read_text() + "\n# mexida depois do selo\n")
        recusou(abrir(mp2), "ALTERADO", "exp2", "7")

        mp8, _ = montar(raiz, env, "exp8", r_passada, selar_param=False)
        recusou(abrir(mp8), "nao ha selo de tipo 'parametros'", "exp8", "8")

        mp9, _ = montar(raiz, env, "exp9", r_passada, mexer_param_antes_do_manifesto=True)
        recusou(abrir(mp9), "nao ha selo de tipo 'parametros'", "exp9", "9")

        mp10, _ = montar(raiz, env, "exp10", r_passada, inicio=int(time.time()) - 3600)
        recusou(abrir(mp10), "nao e anterior ao inicio da coleta", "exp10", "10")

        mp11, _ = montar(raiz, env, "exp11", r_passada, mexer_analisador_antes_do_manifesto=True)
        recusou(abrir(mp11), "diferente do fixado", "exp11", "11a")
        mp11b, _ = montar(raiz, env, "exp11b", r_passada, sha_analisador="0" * 64)
        recusou(abrir(mp11b), "diferente do fixado", "exp11b", "11b")

        mp12, _ = montar(raiz, env, "exp12", r_passada, comando_livre=True)
        recusou(abrir(mp12), "'comando'", "exp12", "12")

        mp14, script14 = montar(raiz, env, "exp14", r_passada, arquivo_analisador="exp/analise-exp2.py")
        recusou(abrir(mp14), "nao e o analisador fixado", "exp14", "14")

        mp15, _ = montar(raiz, env, "exp15", r_passada, sem_inicio=True)
        recusou(abrir(mp15), "inicio_coleta_unix", "exp15", "15")

        mp16, _ = montar(raiz, env, "exp16", r_passada, selar_param=False, forjar_param=True)
        recusou(abrir(mp16), "selos/<id>.json identico", "exp16", "16 linha forjada no LOG")
        mp17, _ = montar(raiz, env, "exp17", r_passada, ots_param=False)
        recusou(abrir(mp17), "selos/<id>.json.ots", "exp17", "17 sem recibo")

        mp18, _ = montar(raiz, env, "exp18", r_passada, relatorios=False)
        recusou(abrir(mp18), "faltam relatorios do exame", "exp18", "18a sem relatorios")
        mp18b, _ = montar(raiz, env, "exp18b", r_passada,
                          mexer_relatorio=("nulo", lambda j: j["parametros"].update(config_sha256="ab" * 32)))
        recusou(abrir(mp18b), "config_sha256", "exp18b", "18b relatorio de outro config")
        mp18c, _ = montar(raiz, env, "exp18c", r_passada, mexer_relatorio=("poder", lambda j: j.update(passou=False)))
        recusou(abrir(mp18c), "faltam relatorios do exame de admissao selados", "exp18c", "18c relatorio reprovado")

        mp19, _ = montar(raiz, env, "exp19", r_passada)
        plantado = raiz / "resultados" / "exp19"
        plantado.mkdir(parents=True)
        beacon(plantado / "assinatura-R1.json", 1)
        (plantado / "resultado.json").write_text(json.dumps({"rejeita_nulo": True, "zona": "Sucesso"}))
        recusou(abrir(mp19), "ja tem arquivos antes da abertura", "exp19", "19 dir_resultado plantado")

        inicio20 = int(time.time()) + 5
        mp20, _ = montar(raiz, env, "exp20", r_passada, inicio=inicio20, esperar_ate=inicio20)
        recusou(abrir(mp20), "selo do manifesto", "exp20", "20 manifesto depois do inicio")

        mp21, _ = montar(raiz, env, "exp21", r_passada)
        r = rodar([raiz / ABRIR_REL, "--manifesto", mp21, "--assinatura", boa, "--raiz", Path(d) / "falsa"], raiz, env)
        conferir(r.returncode == 2 and "unrecognized" in r.stderr and fechado("exp21"), f"21: --raiz ainda aceito: {r.stderr[-200:]}")

        mp22, _ = montar(raiz, env, "exp22", r_passada, log_rel="../fora.jsonl")
        recusou(abrir(mp22), "relativo a raiz", "exp22", "22 caminho com ..")

        # 13 por ultimo: adultera uma linha antiga do log de selos (a seguinte deixa de encadear)
        mp13, _ = montar(raiz, env, "exp13", r_passada)
        log = raiz / "selos" / "LOG.jsonl"
        linhas = log.read_bytes().splitlines(keepends=True)
        reg0 = json.loads(linhas[0])
        reg0["rotulo"] = "adulterado"
        linhas[0] = (json.dumps(reg0, ensure_ascii=False, sort_keys=True) + "\n").encode()
        log.write_bytes(b"".join(linhas))
        recusou(abrir(mp13), "cadeia quebrada", "exp13", "13")

    if falhas:
        print("FALHOU:\n- " + "\n- ".join(falhas))
        sys.exit(1)
    print(f"PASSOU: {total} verificacoes em 22 casos (nao selado, outra rodada, assinatura corrompida, antes de R_fim, "
          "abertura unica com contrato fixo e ambiente minimo, segunda abertura, script alterado, sem selo de parametros, "
          "selo com hash diferente, selo depois do inicio, analisador com hash diferente, comando livre, cadeia quebrada, "
          "analisador fora do fixado, sem inicio, linha forjada no LOG, sem recibo, relatorios do exame, dir_resultado plantado, "
          "manifesto depois do inicio, --raiz, caminho com '..').")


if __name__ == "__main__":
    main()
