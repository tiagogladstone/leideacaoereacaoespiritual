"""
REG-Schumann V1 — Análise Estatística de Anomalias
===================================================
Este script lê os arquivos CSV e detecta desvios > 3 sigma.

Uso:
    python analise_dados.py

Requisitos:
    pip install pandas matplotlib numpy
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import sys
import os

# === CONFIGURAÇÃO DA ANÁLISE ===
ARQUIVO = "REG_DATA_EXEMPLO.csv"  # Mude para o nome do seu arquivo
JANELA_MEDIA = 50   # Suavização (Rolling Window)
LIMITE_SIGMA = 3.0  # Z-Score crítico (3σ = 99.7% de probabilidade de anomalia)

print(f"--- PROCESSANDO ARQUIVO: {ARQUIVO} ---")

try:
    # 1. Carregar Dados
    df = pd.read_csv(ARQUIVO)
    df['Timestamp_Host'] = pd.to_datetime(df['Timestamp_Host'])

    # 2. Análise Estatística Básica
    media_global = df['Valor_Bruto'].mean()
    std_global = df['Valor_Bruto'].std()

    print(f"Total de Amostras: {len(df)}")
    print(f"Média do ADC (Target ~2048): {media_global:.2f}")
    print(f"Desvio Padrão Global (Ruído): {std_global:.2f}")

    # 3. Cálculo do Z-Score e Média Móvel
    df['Media_Movel'] = df['Valor_Bruto'].rolling(window=JANELA_MEDIA).mean()
    df['Std_Movel'] = df['Valor_Bruto'].rolling(window=JANELA_MEDIA).std()
    df['Z_Score'] = (df['Valor_Bruto'] - media_global) / std_global

    # 4. Detecção de Anomalias
    anomalias = df[np.abs(df['Z_Score']) > LIMITE_SIGMA]
    num_anomalias = len(anomalias)

    print(f"\n--- RESULTADO DA BUSCA ---")
    print(f"Eventos Anômalos (> {LIMITE_SIGMA}σ): {num_anomalias}")

    if num_anomalias > 0:
        print("\nHORÁRIOS DAS ANOMALIAS (primeiros 10):")
        for i, row in anomalias.head(10).iterrows():
            hora = row['Timestamp_Host'].strftime('%H:%M:%S.%f')[:-3]
            zscore = row['Z_Score']
            print(f"  → {hora} | Z-Score: {zscore:+.2f}")
        if num_anomalias > 10:
            print(f"  ... e mais {num_anomalias - 10} eventos.")

    # 5. Geração do Gráfico
    plt.figure(figsize=(14, 8))

    # Plot 1: Dados Brutos + Média Móvel
    plt.subplot(2, 1, 1)
    plt.title(f"Fluxo de Entropia Bruta (ADC ESP32) — {ARQUIVO}")
    plt.plot(df['Timestamp_Host'], df['Valor_Bruto'], color='lightgray', 
             label='Raw Noise', linewidth=0.5)
    plt.plot(df['Timestamp_Host'], df['Media_Movel'], color='blue', 
             label=f'Média Móvel ({JANELA_MEDIA})', linewidth=1)
    plt.axhline(y=media_global + 3*std_global, color='r', linestyle='--', label='+3σ')
    plt.axhline(y=media_global - 3*std_global, color='r', linestyle='--', label='-3σ')
    plt.legend(loc='upper right')
    plt.grid(True, alpha=0.3)
    plt.ylabel('Valor ADC (0-4095)')

    # Plot 2: Z-Score
    plt.subplot(2, 1, 2)
    plt.title("Z-Score (Desvio da Normalidade)")
    plt.plot(df['Timestamp_Host'], df['Z_Score'], color='green', linewidth=0.8)
    plt.axhline(y=LIMITE_SIGMA, color='red', linestyle='-', label='Limite Crítico')
    plt.axhline(y=-LIMITE_SIGMA, color='red', linestyle='-')
    plt.scatter(anomalias['Timestamp_Host'], anomalias['Z_Score'], 
                color='red', s=15, zorder=5, label='Anomalias')
    plt.legend(loc='upper right')
    plt.grid(True, alpha=0.3)
    plt.ylabel('Z-Score (σ)')
    plt.xlabel('Tempo')

    plt.tight_layout()
    plt.savefig(ARQUIVO.replace('.csv', '_analise.png'), dpi=150)
    print(f"\nGráfico salvo em: {ARQUIVO.replace('.csv', '_analise.png')}")
    plt.show()

except FileNotFoundError:
    print(f"ERRO: Arquivo '{ARQUIVO}' não encontrado.")
    print("Verifique o nome ou execute o reg_server.py primeiro.")
except Exception as e:
    print(f"ERRO DE ANÁLISE: {e}")
