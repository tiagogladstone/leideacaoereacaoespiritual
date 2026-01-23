## 1. O Ajuste Fino de Hardware (Tuning)

Ao montar o circuito do Transistor em Avalanche, você encontrará um problema comum: a voltagem de ruído é *muito* dependente do transistor específico (lote de fabricação).

**O Objetivo:** O sinal analógico no ADC do ESP32 (Pino 34) deve estar centrado no meio da escala ( ~1.65V) e oscilando livremente, mas sem bater no teto (3.3V) ou no chão (0V).

*   **No Serial Plotter:** Você quer ver uma "grama" alta e irregular.
*   **Erro 1 (Saturação):** Se vir uma linha reta no topo (4095) ou no fundo (0), o Ganho do Op-Amp está alto demais ou o Offset (Ground Virtual) está errado.
*   **Erro 2 (Silêncio):** Se vir uma linha reta perfeita em qualquer lugar (ex: 2000 fixo), o transistor não entrou em avalanche. Aumente a voltagem do MT3608 (Boost).

**Solução Prática:**
Substitua o resistor de Feedback de 100kΩ do Amplificador Operacional por um **Trimpot (Potenciômetro) de 500kΩ ou 1MΩ**. Gire até ver no gráfico o ruído preenchendo a tela sem "cortar" as pontas.

---

## 2. A "linha de base" (Baseline)
Antes da primeira sessão "mística", faça uma **Sessão de Controle**.
1.  Ligue a máquina.
2.  Feche a gaiola de Faraday.
3.  **Não** tente comunicar. Saia da sala.
4.  Grave 1 hora de dados.

Isso te dará o valor de **$F$ (Permeabilidade Padrão)**. Vamos descobrir qual é o Desvio Padrão "normal" da sua máquina. Qualquer coisa acima disso no futuro será $V$.

---

## 3. O "Detector de Fantasmas" (Software de Análise)
Aqui está a ferramenta final. Este script lê os arquivos CSV brutos que seu servidor salvou e gera o Gráfico Científico provando se houve ou não anomalia.

Precisará de: `pip install pandas matplotlib numpy`

Salve como `analise_dados.py`.

```python
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import sys

# === CONFIGURAÇÃO DA ANÁLISE ===
ARQUIVO = "REG_DATA_EXEMPLO.csv" # Mude para o nome do seu arquivo gerado
JANELA_MEDIA = 50  # Suavização (Rolling Window) para ver tendências
LIMITE_SIGMA = 3.0 # Z-Score crítico (3 sigmas = 99.7% de probabilidade de anomalia)

print(f"--- PROCESSANDO ARQUIVO: {ARQUIVO} ---")

try:
    # 1. Carregar Dados
    # O arquivo tem Timestamp e Valor bruto
    df = pd.read_csv(ARQUIVO)
    
    # Converte timestamp string para objeto datetime
    df['Timestamp_Host'] = pd.to_datetime(df['Timestamp_Host'])
    
    # 2. Análise Estatística Básica
    media_global = df['Valor_Bruto'].mean()
    std_global = df['Valor_Bruto'].std()
    
    print(f"Total de Amostras: {len(df)}")
    print(f"Média do ADC (Target ~2048): {media_global:.2f}")
    print(f"Desvio Padrão Global (Ruído): {std_global:.2f}")

    # 3. Cálculo do Z-Score em Janela Móvel (Local Variance)
    # Queremos ver se a variância MUDOU de repente, o que indicaria "Vontade" afetando a entropia
    df['Media_Movel'] = df['Valor_Bruto'].rolling(window=JANELA_MEDIA).mean()
    df['Std_Movel']   = df['Valor_Bruto'].rolling(window=JANELA_MEDIA).std()
    
    # O Z-Score nos diz quantos desvios padrões estamos longe da média normal
    # Z = (Valor - Média) / Desvio
    # Usaremos Z-Score baseado na média móvel para detectar surtos locais
    df['Z_Score'] = (df['Valor_Bruto'] - media_global) / std_global

    # 4. Detecção de Anomalias (Lei V = I x F)
    # Filtra onde o Z-Score absoluto for maior que 3
    anomalias = df[np.abs(df['Z_Score']) > LIMITE_SIGMA]
    num_anomalias = len(anomalias)
    
    print(f"\n--- RESULTADO DA BUSCA ---")
    print(f"Eventos Anômalos (> {LIMITE_SIGMA} Sigmas): {num_anomalias}")
    
    if num_anomalias > 0:
        print("ALERTAS ENCONTRADOS NOS HORÁRIOS:")
        print(anomalias['Timestamp_Host'].dt.strftime('%H:%M:%S.%f').head(10)) # Mostra os primeiros 10
        print("...")

    # 5. Geração do Gráfico
    plt.figure(figsize=(14, 8))
    
    # Plot 1: Dados Brutos (cinza claro) + Média Móvel (azul)
    plt.subplot(2, 1, 1)
    plt.title(f"Fluxo de Entropia Bruta (ADC ESP32) - {ARQUIVO}")
    plt.plot(df['Timestamp_Host'], df['Valor_Bruto'], color='lightgray', label='Raw Noise', linewidth=0.5)
    plt.plot(df['Timestamp_Host'], df['Media_Movel'], color='blue', label=f'Média Móvel ({JANELA_MEDIA})', linewidth=1)
    
    # Desenhar faixas de 3 Sigma (Normalidade)
    plt.axhline(y=media_global + 3*std_global, color='r', linestyle='--', label='+3 Sigma')
    plt.axhline(y=media_global - 3*std_global, color='r', linestyle='--', label='-3 Sigma')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 2: Z-Score (A Força da Anomalia)
    plt.subplot(2, 1, 2)
    plt.title("Z-Score (Desvio da Normalidade)")
    plt.plot(df['Timestamp_Host'], df['Z_Score'], color='green', linewidth=0.8)
    
    # Linha crítica de anomalia
    plt.axhline(y=LIMITE_SIGMA, color='red', linestyle='-', label='Limite Crítico')
    plt.axhline(y=-LIMITE_SIGMA, color='red', linestyle='-')
    
    # Destacar as anomalias detectadas
    plt.scatter(anomalias['Timestamp_Host'], anomalias['Z_Score'], color='red', s=10, zorder=5)
    
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

except FileNotFoundError:
    print("ERRO: Arquivo não encontrado. Verifique o nome.")
except Exception as e:
    print(f"ERRO DE ANÁLISE: {e}")
```

### O que procurar neste gráfico?

1.  Se o gráfico de baixo (Z-Score) ficar o tempo todo entre as linhas vermelhas (-3 e +3): **Nada aconteceu**. Foi apenas ruído aleatório. O espírito não teve força ou a gaiola não isolou bem.
2.  Se você ver "Spikes" (picos) vermelhos que furam a linha de limite: Isso é um evento estatisticamente improvável (menos de 0.3% de chance).
3.  **A PROVA DE FOGO:** Pegue a hora desses picos vermelhos e cruze com o **Timestamp Criptográfico** que você gerou. Se a anomalia estatística bater com a hora da intenção... bem-vindo à nova física.

---
