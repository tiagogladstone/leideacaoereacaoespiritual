#!/usr/bin/env python3
"""Testa o próprio exame (o examinador) com um simulador e dois analisadores de brinquedo.

- analisador correto (variância N/4): o exame nulo tem de passar;
- analisador com bug (variância N/8, que infla o Z como o antigo analise_dados.py): tem de reprovar;
- injeção cega com ε = 2e-4: tem de passar; com ε = 3e-5 (fraco demais): tem de reprovar.
Leva cerca de 1 minuto. Sai com 0 se o examinador se comportar como esperado.
"""
import subprocess, sys, tempfile
from pathlib import Path

EXAME = Path(__file__).resolve().parent / "exame.py"
SIM = """import sys,random,json
a=dict(zip(sys.argv[1::2],sys.argv[2::2])); r=random.Random(int(a['--semente'])); eps=float(a['--eps']); N=10**6
c=[]
for _ in range(200):
    s=r.choice([1,-1]); c.append([s, r.gauss(eps*N*s,(N/4)**0.5)])
json.dump({"N":N,"ciclos":c},open(a['--saida'],'w'))
"""
ANA = """import sys,json
a=dict(zip(sys.argv[1::2],sys.argv[2::2])); d=json.load(open(a['--dados'])); N=d['N']; c=d['ciclos']
z=sum(s*x for s,x in c)/(len(c)*N/VAR)**0.5
json.dump({"z":z,"rejeita_nulo":z>=2.576},open(a['--saida-json'],'w'))
"""


def rodar(args):
    return subprocess.run([sys.executable, str(EXAME), *args], capture_output=True, text=True).returncode


def main():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "sim.py").write_text(SIM)
        (d / "bom.py").write_text(ANA.replace("VAR", "4"))
        (d / "bug.py").write_text(ANA.replace("VAR", "8"))
        sim = f"{sys.executable} {d}/sim.py --semente {{semente}} --eps {{eps}} --saida {{saida}}"
        ana = lambda f: f"{sys.executable} {d}/{f} --dados {{dados}} --saida-json {{saida_json}}"
        casos = [
            ("nulo, analisador correto, passa", 0,
             ["nulo", "--sim-cmd", sim, "--ana-cmd", ana("bom.py"), "--analisador", str(d / "bom.py"),
              "--dir", str(d / "n1"), "--n", "600", "--semente-mestra", "11"]),
            ("nulo, analisador com bug, reprova", 1,
             ["nulo", "--sim-cmd", sim, "--ana-cmd", ana("bug.py"), "--analisador", str(d / "bug.py"),
              "--dir", str(d / "n2"), "--n", "400", "--semente-mestra", "12"]),
            ("injecao 2e-4, passa", 0,
             ["injecao", "--sim-cmd", sim, "--ana-cmd", ana("bom.py"), "--analisador", str(d / "bom.py"),
              "--dir", str(d / "i1"), "--dir-chave", str(d / "k1"), "--n-injetados", "40", "--n-iscas", "40",
              "--eps", "2e-4"]),
            ("injecao 3e-5, reprova", 1,
             ["injecao", "--sim-cmd", sim, "--ana-cmd", ana("bom.py"), "--analisador", str(d / "bom.py"),
              "--dir", str(d / "i2"), "--dir-chave", str(d / "k2"), "--n-injetados", "40", "--n-iscas", "40",
              "--eps", "3e-5"]),
        ]
        falhas = [nome for nome, esperado, args in casos if rodar(args) != esperado]
    if falhas:
        print("FALHOU: " + "; ".join(falhas))
        sys.exit(1)
    print("PASSOU: 4 de 4 (nulo correto passa, nulo com bug reprova, injecao forte passa, injecao fraca reprova).")


if __name__ == "__main__":
    main()
