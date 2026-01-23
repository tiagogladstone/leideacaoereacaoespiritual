#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════════════
VALIDADOR DE ALEATORIEDADE T.R.I. v2.0
Teoria da Ressonância Intencional - Calibração de Hardware

Testes estatísticos para garantir que o gerador de números aleatórios (TRNG)
está funcionando corretamente ANTES de iniciar experimentos.

Baseado nos padrões NIST SP 800-22 para testes de aleatoriedade.
═══════════════════════════════════════════════════════════════════════════════

Uso:
    python validar_aleatoriedade.py <arquivo.csv>

Requisitos:
    pip install numpy scipy pandas
    
IMPORTANTE:
    Execute este script com pelo menos 100.000 amostras de CALIBRAÇÃO
    (modo CAL no ESP32) antes de usar o detector para experimentos reais.
"""

import numpy as np
from scipy import stats
import pandas as pd
import sys
import os

# === CONFIGURAÇÃO ===
MIN_BITS_RECOMENDADO = 100000
ALPHA = 0.01  # Nível de significância (p < 0.01 = falha)


def frequency_test(bits):
    """
    Teste de Frequência (Monobit) - NIST SP 800-22
    
    Verifica se o número de 0s e 1s é aproximadamente igual.
    H0: A sequência é aleatória (proporção 50/50)
    """
    n = len(bits)
    s = np.sum(bits) * 2 - n  # Converte 0/1 para -1/+1 e soma
    s_obs = abs(s) / np.sqrt(n)
    p_value = 2 * (1 - stats.norm.cdf(s_obs))
    
    prop_1s = np.mean(bits)
    return {
        'nome': 'Frequência (Monobit)',
        'p_value': p_value,
        'passou': p_value > ALPHA,
        'detalhes': f'Proporção de 1s: {prop_1s:.4f} (esperado: 0.5000)'
    }


def runs_test(bits):
    """
    Teste de Runs (Sequências) - NIST SP 800-22
    
    Verifica se a quantidade de "runs" (sequências consecutivas de 0s ou 1s)
    está dentro do esperado para uma sequência aleatória.
    """
    n = len(bits)
    pi = np.mean(bits)
    
    # Pré-teste: proporção deve estar perto de 0.5
    tau = 2 / np.sqrt(n)
    if abs(pi - 0.5) >= tau:
        return {
            'nome': 'Runs (Sequências)',
            'p_value': 0.0,
            'passou': False,
            'detalhes': f'FALHA no pré-teste: π = {pi:.4f}, |π - 0.5| = {abs(pi-0.5):.4f} ≥ τ = {tau:.4f}'
        }
    
    # Conta runs
    runs = 1
    for i in range(1, n):
        if bits[i] != bits[i-1]:
            runs += 1
    
    # Calcula estatística
    expected_runs = 2 * n * pi * (1 - pi) + 1
    variance = 2 * n * pi * (1 - pi) * (2 * pi * (1 - pi) - 1)
    
    if variance <= 0:
        return {
            'nome': 'Runs (Sequências)',
            'p_value': 0.0,
            'passou': False,
            'detalhes': 'Variância inválida (≤ 0)'
        }
    
    z = (runs - expected_runs) / np.sqrt(variance)
    p_value = 2 * (1 - stats.norm.cdf(abs(z)))
    
    return {
        'nome': 'Runs (Sequências)',
        'p_value': p_value,
        'passou': p_value > ALPHA,
        'detalhes': f'Runs observados: {runs}, esperados: {expected_runs:.0f}'
    }


def chi_square_test(bits, block_size=8):
    """
    Teste Chi-quadrado em blocos
    
    Agrupa bits em blocos e verifica se a distribuição das somas
    segue a distribuição binomial esperada.
    """
    n_blocks = len(bits) // block_size
    if n_blocks < 10:
        return {
            'nome': f'Chi-quadrado ({block_size}-bit)',
            'p_value': 0.0,
            'passou': False,
            'detalhes': 'Dados insuficientes para o teste'
        }
    
    blocks = bits[:n_blocks * block_size].reshape(n_blocks, block_size)
    sums = np.sum(blocks, axis=1)
    
    # Frequência observada
    observed = np.bincount(sums, minlength=block_size+1)
    
    # Frequência esperada (distribuição binomial)
    expected = n_blocks * stats.binom.pmf(np.arange(block_size+1), block_size, 0.5)
    
    # Agrupa bins com poucas observações (< 5)
    mask = expected >= 5
    if np.sum(mask) < 2:
        return {
            'nome': f'Chi-quadrado ({block_size}-bit)',
            'p_value': 0.0,
            'passou': False,
            'detalhes': 'Bins insuficientes com n ≥ 5'
        }
    
    chi2 = np.sum((observed[mask] - expected[mask])**2 / expected[mask])
    df = np.sum(mask) - 1
    p_value = 1 - stats.chi2.cdf(chi2, df)
    
    return {
        'nome': f'Chi-quadrado ({block_size}-bit)',
        'p_value': p_value,
        'passou': p_value > ALPHA,
        'detalhes': f'χ² = {chi2:.2f}, df = {df}'
    }


def longest_run_test(bits):
    """
    Teste de Longest Run (Maior Sequência)
    
    Verifica se o tamanho da maior sequência de 1s consecutivos
    está dentro do esperado.
    """
    n = len(bits)
    
    # Encontra todas as runs de 1s
    runs_of_ones = []
    current_run = 0
    for bit in bits:
        if bit == 1:
            current_run += 1
        else:
            if current_run > 0:
                runs_of_ones.append(current_run)
            current_run = 0
    if current_run > 0:
        runs_of_ones.append(current_run)
    
    if len(runs_of_ones) == 0:
        return {
            'nome': 'Longest Run',
            'p_value': 0.0,
            'passou': False,
            'detalhes': 'Nenhuma run de 1s encontrada!'
        }
    
    longest = max(runs_of_ones)
    
    # Valor esperado aproximado para longest run
    # Para n bits, E[longest run] ≈ log2(n)
    expected_longest = np.log2(n)
    
    # Critério heurístico: longest run não deve ser muito maior que esperado
    # (Um teste formal requereria tabulação de distribuição)
    ratio = longest / expected_longest
    
    passou = ratio < 3.0  # Heurística: até 3x o esperado
    
    return {
        'nome': 'Longest Run',
        'p_value': None,  # Teste heurístico
        'passou': passou,
        'detalhes': f'Maior run: {longest} (esperado ~{expected_longest:.0f})'
    }


def autocorrelation_test(bits, lag=1):
    """
    Teste de Autocorrelação
    
    Verifica se há correlação entre bits consecutivos.
    """
    n = len(bits)
    if n < lag + 100:
        return {
            'nome': f'Autocorrelação (lag={lag})',
            'p_value': 0.0,
            'passou': False,
            'detalhes': 'Dados insuficientes'
        }
    
    # Converte para -1/+1
    x = bits * 2 - 1
    
    # Calcula autocorrelação
    autocorr = np.sum(x[:-lag] * x[lag:]) / (n - lag)
    
    # Estatística de teste
    se = 1 / np.sqrt(n - lag)
    z = autocorr / se
    p_value = 2 * (1 - stats.norm.cdf(abs(z)))
    
    return {
        'nome': f'Autocorrelação (lag={lag})',
        'p_value': p_value,
        'passou': p_value > ALPHA,
        'detalhes': f'r = {autocorr:.4f}'
    }


def validar_arquivo(filepath, n_bits=None):
    """Executa todos os testes de validação."""
    
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║         VALIDADOR DE ALEATORIEDADE T.R.I. v2.0                ║")
    print("║              Calibração de Hardware TRNG                      ║")
    print("╚═══════════════════════════════════════════════════════════════╝")
    print(f"\nArquivo: {filepath}")
    
    # === CARREGA DADOS ===
    df = pd.read_csv(filepath)
    
    # Detecta coluna de bits
    if 'bit' in df.columns:
        bits = df['bit'].values
    elif 'Bit' in df.columns:
        bits = df['Bit'].values
    else:
        # Converte valor raw para bit
        bits = (df['Valor_Bruto'].values >= 2048).astype(int)
    
    # Limita se necessário
    if n_bits:
        bits = bits[:n_bits]
    
    print(f"Total de bits carregados: {len(bits):,}")
    
    if len(bits) < MIN_BITS_RECOMENDADO:
        print(f"\n⚠️  AVISO: Recomenda-se pelo menos {MIN_BITS_RECOMENDADO:,} bits para validação confiável.")
        print(f"   Você tem apenas {len(bits):,} bits.\n")
    
    # === ESTATÍSTICAS BÁSICAS ===
    print(f"\n{'═'*60}")
    print("              ESTATÍSTICAS BÁSICAS")
    print(f"{'═'*60}")
    print(f"Total de bits:       {len(bits):,}")
    print(f"Quantidade de 0s:    {np.sum(bits == 0):,} ({100*np.mean(bits == 0):.2f}%)")
    print(f"Quantidade de 1s:    {np.sum(bits == 1):,} ({100*np.mean(bits == 1):.2f}%)")
    print(f"Proporção de 1s:     {np.mean(bits):.6f} (esperado: 0.500000)")
    
    # === EXECUTA TESTES ===
    print(f"\n{'═'*60}")
    print("              TESTES DE ALEATORIEDADE")
    print(f"{'═'*60}")
    print(f"Nível de significância: α = {ALPHA}")
    print()
    
    testes = [
        frequency_test(bits),
        runs_test(bits),
        chi_square_test(bits, 8),
        chi_square_test(bits, 16),
        longest_run_test(bits),
        autocorrelation_test(bits, 1),
        autocorrelation_test(bits, 2),
    ]
    
    passou_todos = True
    for teste in testes:
        status = "✅ PASSOU" if teste['passou'] else "❌ FALHOU"
        if not teste['passou']:
            passou_todos = False
        
        if teste['p_value'] is not None:
            print(f"{teste['nome']:30s} p = {teste['p_value']:.6f}  {status}")
        else:
            print(f"{teste['nome']:30s} (heurístico)      {status}")
        print(f"   └─ {teste['detalhes']}")
        print()
    
    # === RESULTADO FINAL ===
    print("═"*60)
    if passou_todos:
        print("  ✅ RESULTADO: HARDWARE CALIBRADO CORRETAMENTE")
        print()
        print("  O gerador de números aleatórios (TRNG) está funcionando")
        print("  dentro dos parâmetros esperados. Você pode prosseguir")
        print("  com os experimentos.")
    else:
        print("  ❌ RESULTADO: PROBLEMA DETECTADO!")
        print()
        print("  O hardware não está produzindo números verdadeiramente")
        print("  aleatórios. Verifique:")
        print()
        print("  1. Tensão do MT3608 (deve ser 12V+)")
        print("  2. Ganho do Op-Amp (ajuste o trimpot)")
        print("  3. Conexões soltas ou má soldagem")
        print("  4. Interferência eletromagnética (gaiola de Faraday)")
        print("  5. Transistor BC547 danificado")
        print()
        print("  Não use o detector para experimentos até resolver!")
    print("═"*60)
    
    return passou_todos


# === MAIN ===
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║         VALIDADOR DE ALEATORIEDADE T.R.I. v2.0                ║")
        print("╚═══════════════════════════════════════════════════════════════╝")
        print()
        print("Uso: python validar_aleatoriedade.py <arquivo.csv> [n_bits]")
        print()
        print("Exemplos:")
        print("  python validar_aleatoriedade.py calibracao.csv")
        print("  python validar_aleatoriedade.py calibracao.csv 100000")
        print()
        print("IMPORTANTE:")
        print("  Execute este script ANTES de usar o detector para experimentos.")
        print("  Colete pelo menos 100.000 amostras em modo CAL no ESP32.")
        sys.exit(1)
    
    arquivo = sys.argv[1]
    n_bits = int(sys.argv[2]) if len(sys.argv) > 2 else None
    
    if not os.path.exists(arquivo):
        print(f"ERRO: Arquivo '{arquivo}' não encontrado.")
        sys.exit(1)
    
    sucesso = validar_arquivo(arquivo, n_bits)
    sys.exit(0 if sucesso else 1)
