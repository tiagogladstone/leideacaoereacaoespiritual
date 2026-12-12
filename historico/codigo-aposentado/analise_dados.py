#!/usr/bin/env python3
# APOSENTADO (T-066): fabrica significancia (bug df_cond.index // TRIAL_SIZE). NAO USAR.
# Substituido pelo analisador novo (T-063). Mantido so como registro historico; o codigo abaixo nao foi alterado.
"""
═══════════════════════════════════════════════════════════════════════════════
ANALISADOR DE DADOS T.R.I. v2.0
Teoria da Ressonância Intencional - Análise Estatística

Baseado na metodologia PEAR (Princeton 1979-2007)
═══════════════════════════════════════════════════════════════════════════════

Uso:
    python analise_dados.py <arquivo.csv>

Requisitos:
    pip install pandas matplotlib numpy scipy
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import sys
import os

# === CONFIGURAÇÃO DA ANÁLISE ===
TRIAL_SIZE = 200    # Bits por trial (padrão PEAR)
SIGMA_TRIAL = 7.07  # Desvio padrão esperado (√50 ≈ 7.07)

def analisar_arquivo(filepath):
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║            ANALISADOR T.R.I. v2.0                             ║")
    print("╚═══════════════════════════════════════════════════════════════╝")
    print(f"\nArquivo: {filepath}\n")
    
    # === 1. CARREGA DADOS ===
    df = pd.read_csv(filepath)
    print(f"Total de amostras: {len(df):,}")
    
    # Detecta coluna de bits
    if 'bit' in df.columns:
        bit_col = 'bit'
    elif 'Bit' in df.columns:
        bit_col = 'Bit'
    else:
        # Converte valor raw para bit
        df['bit'] = (df['Valor_Bruto'] >= 2048).astype(int)
        bit_col = 'bit'
    
    # === 2. AGRUPA POR TRIAL (200 BITS) ===
    df['trial'] = df.index // TRIAL_SIZE
    trials = df.groupby('trial')[bit_col].sum()
    
    print(f"Total de trials: {len(trials):,}")
    
    # === 3. ESTATÍSTICAS DESCRITIVAS ===
    print(f"\n{'═'*60}")
    print("              ESTATÍSTICAS DESCRITIVAS")
    print(f"{'═'*60}")
    print(f"Média das somas:     {trials.mean():.4f} (esperado: 100.0000)")
    print(f"Desvio padrão:       {trials.std():.4f} (esperado: ~7.0711)")
    print(f"Mínimo:              {trials.min()}")
    print(f"Máximo:              {trials.max()}")
    
    # === 4. TESTE DE HIPÓTESE ===
    z_global = (trials.mean() - 100) / (SIGMA_TRIAL / np.sqrt(len(trials)))
    p_value = 2 * (1 - stats.norm.cdf(abs(z_global)))
    
    print(f"\n{'═'*60}")
    print("              TESTE DE HIPÓTESE")
    print(f"{'═'*60}")
    print(f"Z-score global:      {z_global:+.4f}")
    print(f"P-value (bicaudal):  {p_value:.6f}")
    
    if abs(z_global) > 2.576:
        resultado = "*** ALTAMENTE SIGNIFICATIVO (p < 0.01) ***"
    elif abs(z_global) > 1.96:
        resultado = "** SIGNIFICATIVO (p < 0.05) **"
    elif abs(z_global) > 1.645:
        resultado = "* MARGINALMENTE SIGNIFICATIVO (p < 0.10) *"
    else:
        resultado = "Não significativo"
    
    print(f"Resultado: {resultado}")
    
    # Teste de normalidade
    sample_size = min(5000, len(trials))
    _, p_norm = stats.shapiro(trials[:sample_size])
    print(f"\nTeste de normalidade (Shapiro-Wilk): p = {p_norm:.4f}")
    
    # === 5. ANÁLISE POR CONDIÇÃO (SE DISPONÍVEL) ===
    if 'intencao' in df.columns:
        print(f"\n{'═'*60}")
        print("              ANÁLISE POR CONDIÇÃO")
        print(f"{'═'*60}")
        
        for cond in df['intencao'].unique():
            df_cond = df[df['intencao'] == cond]
            df_cond = df_cond.copy()
            df_cond['trial_local'] = df_cond.index // TRIAL_SIZE
            trials_cond = df_cond.groupby('trial_local')[bit_col].sum()
            
            if len(trials_cond) > 0:
                z_cond = (trials_cond.mean() - 100) / (SIGMA_TRIAL / np.sqrt(len(trials_cond)))
                print(f"\n{cond}:")
                print(f"  Trials: {len(trials_cond):,}")
                print(f"  Média: {trials_cond.mean():.3f}")
                print(f"  Z-score: {z_cond:+.3f}")
    
    # === 6. GRÁFICOS ===
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f'Análise T.R.I. v2.0 - {os.path.basename(filepath)}', fontsize=14, fontweight='bold')
    
    # Histograma das somas
    axes[0, 0].hist(trials, bins=30, edgecolor='black', alpha=0.7, color='steelblue')
    axes[0, 0].axvline(100, color='red', linestyle='--', linewidth=2, label='Esperado (100)')
    axes[0, 0].axvline(trials.mean(), color='green', linestyle='-', linewidth=2, 
                       label=f'Observado ({trials.mean():.2f})')
    axes[0, 0].set_xlabel('Soma do Trial (200 bits)')
    axes[0, 0].set_ylabel('Frequência')
    axes[0, 0].set_title('Distribuição das Somas')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Soma cumulativa dos desvios
    cumsum = (trials - 100).cumsum()
    axes[0, 1].plot(cumsum, color='steelblue', linewidth=1)
    axes[0, 1].axhline(0, color='red', linestyle='--', linewidth=1)
    axes[0, 1].fill_between(range(len(cumsum)), cumsum, 0, alpha=0.3)
    axes[0, 1].set_xlabel('Trial #')
    axes[0, 1].set_ylabel('Desvio Cumulativo')
    axes[0, 1].set_title('Soma Cumulativa dos Desvios')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Z-scores por trial
    z_scores = (trials - 100) / SIGMA_TRIAL
    axes[1, 0].plot(z_scores, alpha=0.7, linewidth=0.8, color='steelblue')
    axes[1, 0].axhline(0, color='black', linestyle='-', linewidth=1)
    axes[1, 0].axhline(2, color='red', linestyle='--', alpha=0.7, label='±2σ')
    axes[1, 0].axhline(-2, color='red', linestyle='--', alpha=0.7)
    axes[1, 0].axhline(3, color='darkred', linestyle=':', alpha=0.7, label='±3σ')
    axes[1, 0].axhline(-3, color='darkred', linestyle=':', alpha=0.7)
    axes[1, 0].set_xlabel('Trial #')
    axes[1, 0].set_ylabel('Z-score')
    axes[1, 0].set_title('Z-scores por Trial')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # Q-Q plot
    stats.probplot(trials, dist="norm", plot=axes[1, 1])
    axes[1, 1].set_title('Q-Q Plot (Teste de Normalidade)')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    # Salva gráfico
    output_file = filepath.replace('.csv', '_analise.png')
    plt.savefig(output_file, dpi=150, bbox_inches='tight')
    print(f"\n{'═'*60}")
    print(f"Gráfico salvo em: {output_file}")
    print(f"{'═'*60}")
    
    plt.show()
    
    return {
        'trials': len(trials),
        'media': trials.mean(),
        'z_score': z_global,
        'p_value': p_value
    }

# === MAIN ===
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python analise_dados.py <arquivo.csv>")
        print("\nExemplo:")
        print("  python analise_dados.py REG_DATA_2026-01-22.csv")
        sys.exit(1)
    
    arquivo = sys.argv[1]
    
    if not os.path.exists(arquivo):
        print(f"ERRO: Arquivo '{arquivo}' não encontrado.")
        sys.exit(1)
    
    analisar_arquivo(arquivo)
