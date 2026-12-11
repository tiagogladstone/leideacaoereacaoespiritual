#!/usr/bin/env python3
"""Testa o próprio exame (o examinador) com um simulador e analisadores de brinquedo.

O simulador gera M = 8.467 ciclos de n = 10⁶ bits (a escala do N cheio do PM §3.6) com
d ~ Normal(eps·n·s, √(κ·n/4)); κ = 4 no cenário B_inflada_4x e 1 nos demais.
O analisador correto decide com V_dec = max(V_bin, V_rand), Z_dec ≥ 2,576 e ε_sup < 1,5e-5
(o simulador de brinquedo não tem SILÊNCIO nem estrutura serial, então V_SIL e V_TS ficam de fora).
Casos, com N reduzido para o teste levar poucos minutos:
  1. nulo, analisador correto: passa;
  2. nulo, variância N/8 (infla o Z, como o antigo analise_dados.py): reprova;
  3. estresse 4×, analisador correto: passa no teto;
  4. estresse 4×, analisador que usa só V_bin = M·n/4: reprova no teto;
  5. poder com eps = 2,7e-5 × √max(1, κ̂), κ̂ = 1: passa;
  6. poder com eps_base = 1e-5 (sem poder): reprova;
  7. cobertura com eps = 1,5e-5, analisador correto: passa;
  8. cobertura com o erro padrão do ε_sup dividido por 4 (Z correto, ε_sup estreito demais): reprova.
Os casos 5 a 8 usam sorteio do sistema (são cegos), então têm chance de ~1% de falha
espúria cada. Sai com 0 se o examinador se comportar como esperado.
"""
import subprocess, sys, tempfile
from pathlib import Path

EXAME = Path(__file__).resolve().parent / "exame.py"
SIM = """import sys,random,json
a=dict(zip(sys.argv[1::2],sys.argv[2::2])); r=random.Random(int(a['--semente'])); eps=float(a['--eps'])
n=10**6; M=8467; k=4.0 if a['--cenario']=='B_inflada_4x' else 1.0; sd=(k*n/4)**0.5
s=[r.choice((1,-1)) for _ in range(M)]
json.dump({"n":n,"s":s,"d":[r.gauss(eps*n*x,sd) for x in s]},open(a['--saida'],'w'))
"""
ANA = """import sys,json
a=dict(zip(sys.argv[1::2],sys.argv[2::2])); D=json.load(open(a['--dados'])); n=D['n']; s=D['s']; d=D['d']; M=len(d)
S=sum(x*y for x,y in zip(s,d)); Vbin=M*n/4; Vrand=sum(y*y for y in d)
V=VARIANCIA
z=S/V**0.5; ep=V**0.5/(M*n)/EPFATOR; sup=S/(M*n)+1.645*ep
zona='Sucesso' if z>=2.576 else ('Fracasso' if sup<1.5e-5 else 'Inconclusivo')
json.dump({"z":z,"rejeita_nulo":zona=='Sucesso',"zona":zona},open(a['--saida-json'],'w'))
"""
VARIANTES = {
    "bom.py": ("max(Vbin,Vrand)", "1"),
    "bug_n8.py": ("Vbin/2", "1"),
    "so_vbin.py": ("Vbin", "1"),
    "bug_ep4.py": ("max(Vbin,Vrand)", "4"),
}


def rodar(args):
    return subprocess.run([sys.executable, str(EXAME), *args], capture_output=True, text=True)


def main():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "sim.py").write_text(SIM)
        for nome, (v, f) in VARIANTES.items():
            (d / nome).write_text(ANA.replace("VARIANCIA", v).replace("EPFATOR", f))
        sim = f"{sys.executable} {d}/sim.py --semente {{semente}} --eps {{eps}} --saida {{saida}} --cenario {{cenario}}"

        def base(parte, ana, sub, extra):
            return [parte, "--sim-cmd", sim,
                    "--ana-cmd", f"{sys.executable} {d}/{ana} --dados {{dados}} --saida-json {{saida_json}}",
                    "--analisador", str(d / ana), "--dir", str(d / sub), *extra]

        casos = [
            ("1 nulo correto passa", 0, base("nulo", "bom.py", "n1", ["--n", "400", "--semente-mestra", "1"])),
            ("2 nulo com N/8 reprova", 1, base("nulo", "bug_n8.py", "n2", ["--n", "300", "--semente-mestra", "2"])),
            ("3 estresse 4x correto passa", 0, base("estresse", "bom.py", "e1",
                                                    ["--n", "300", "--cenarios", "B_inflada_4x", "--semente-mestra", "3"])),
            ("4 estresse 4x so V_bin reprova", 1, base("estresse", "so_vbin.py", "e2",
                                                       ["--n", "300", "--cenarios", "B_inflada_4x", "--semente-mestra", "4"])),
            ("5 poder 2,7e-5 passa", 0, base("poder", "bom.py", "p1",
                                             ["--dir-chave", str(d / "k1"), "--kappa", "1", "--n", "40", "--min-cruzar", "38"])),
            ("6 poder 1e-5 reprova", 1, base("poder", "bom.py", "p2",
                                             ["--dir-chave", str(d / "k2"), "--kappa", "1", "--eps-base", "1e-5",
                                              "--n", "40", "--min-cruzar", "38"])),
            ("7 cobertura correta passa", 0, base("cobertura", "bom.py", "c1",
                                                  ["--dir-chave", str(d / "k3"), "--n", "80", "--max-fracasso", "9"])),
            ("8 cobertura com eps_sup 4x estreito reprova", 1, base("cobertura", "bug_ep4.py", "c2",
                                                                    ["--dir-chave", str(d / "k4"), "--n", "80",
                                                                     "--max-fracasso", "9"])),
        ]
        falhas = []
        for nome, esperado, args in casos:
            r = rodar(args)
            ok = r.returncode == esperado
            print(("ok   " if ok else "FALHA") + f" {nome} (saida {r.returncode})")
            if not ok:
                falhas.append(f"{nome}: {r.stdout[-400:]} {r.stderr[-300:]}")
    if falhas:
        print("FALHOU:\n- " + "\n- ".join(falhas))
        sys.exit(1)
    print(f"PASSOU: {len(casos)} de {len(casos)}.")


if __name__ == "__main__":
    main()
