# 📄 Random Event Generator Qualification, Calibration, and Analysis

## Dados do Artigo

| Campo | Informação |
|-------|------------|
| **Título Original** | Random Event Generator Qualification, Calibration, and Analysis |
| **Autores** | R. D. Nelson, G. J. Bradish, Y. H. Dobyns |
| **Ano** | 1989 |
| **Publicação** | Technical Note PEAR 89001, Princeton Engineering Anomalies Research |
| **Páginas** | 46 |
| **Fonte** | PEAR Laboratory / ICRL |
| **Link** | https://icrl.org/papers/ |

---

## ⭐ Relevância para o Projeto

**NÍVEL: ⭐⭐⭐ FUNDAMENTAL**

Este artigo é **o manual técnico definitivo** para validar REGs:
- Como qualificar que o REG é realmente aleatório
- Como calibrar o equipamento antes dos experimentos
- Como analisar os dados corretamente
- Bateria completa de testes estatísticos

---

## 🔧 Procedimentos de Qualificação

### 1. Testes de Circuito

| Testpoint | Função | Verificação |
|-----------|--------|-------------|
| **TP 2** | Timer de duração | Pulso correto |
| **TP 5** | Sinais de amostragem | Taxa de 1000 Hz |
| **TP 6** | Ruído branco (saída do diodo) | Distribuição correta |
| **TP 7/8** | Pulsos positivos/negativos | Contagem correta |
| **A.O.** | Voltagem analógica da média | Acumulação progressiva |

### 2. Testes de Vulnerabilidade Ambiental

| Fator | Resultado PEAR |
|-------|----------------|
| **Temperatura** | Efeito negligível na faixa operacional |
| **EMI/EMC** | Sem efeito detectável (blindagem) |
| **Campos magnéticos estáticos** | Sem efeito detectável |
| **Surtos de tensão** | Protegido por transformador de isolação |

### 3. Failsafes Implementados pelo PEAR

| Proteção | Descrição |
|----------|-----------|
| **Monoestável no botão** | Previne múltiplos triggers |
| **Transformador de isolação** | Proteção contra surtos |
| **Circuito de monitoramento** | Desliga se tensão/corrente fora do padrão |
| **Contador de amostras** | Falha se não atingir 200 bits |
| **Monitoramento térmico** | Mantém temperatura dentro da janela |

---

## 📊 Bateria de Testes Estatísticos

### Testes Aplicados aos Dados de Calibração

| Teste | Propósito | Critério |
|-------|-----------|----------|
| **Média e desvio padrão** | Verificar μ=100, σ=7.07 | Estatisticamente indistinguível |
| **z-score / t-score** | Desvio da média esperada | z = N^(1/2)(M-μ)/σ |
| **Chi-quadrado (8 e 16 df)** | Goodness-of-fit | p > 0.05 |
| **Skew e Kurtosis** | Normalidade da distribuição | Valores padronizados |
| **Autocorrelação** | Independência serial | \|r\| < 0.02 para lag 1-50 |
| **Espectro de Fourier** | Periodicidades ocultas | Flat spectrum |
| **Kolmogorov-Smirnov** | CDF vs. teórica | p > 0.05 |
| **Runs test** | Sequências repetidas | Proporções esperadas |
| **Arcsine law** | Random walk | Comparação com teoria |
| **Lei do logaritmo iterado** | Excursões máximas | z_max(N) = √(2ln(ln N)) |

### Fórmulas Estatísticas Principais

**Z-score:**
```
z = N^(1/2) × (M - μ) / σ
```

**t-score:**
```
t = N^(1/2) × (M - μ) / s
```

**Onde:**
- N = número de trials
- M = média empírica
- μ = média teórica (100)
- σ = desvio padrão teórico (7.07)
- s = desvio padrão empírico

---

## 🔬 Protocolo Tripolar Explicado

> "The experimental protocols are invariably 'tripolar' in format: data are generated in runs of 50, 100, or 1000 trials under three interspersed, prerecorded directional intentions with all other conditions held constant."

### Por que Tripolar?

> "This design provides the **ultimate control** against physical artifact, since any such spurious influence would have to correlate with the operator's prestated intentions in order to produce any systematic bias in the output data."

| Intenção | Código | Objetivo | Uso |
|----------|--------|----------|-----|
| **High** | HI | Aumentar média acima de 100 | Condição experimental |
| **Low** | LO | Diminuir média abaixo de 100 | Condição experimental |
| **Baseline** | BL | Sem intenção | Controle interno |

### Estrutura de uma Série Experimental

| Parâmetro | Valor |
|-----------|-------|
| **Trials por série** | 1000-5000 por intenção |
| **Bits por trial** | 200 |
| **Total por série** | 3000-15000 trials (HI + LO + BL) |
| **Operador** | Único por série |
| **Repetições** | Múltiplas séries acumuladas |

---

## 📋 Logbook de Calibração (Template)

Baseado na Tabela II do artigo:

| Data | Run# | Trials | Média | σ | z-score | χ² (8df) | Resultado |
|------|------|--------|-------|---|---------|----------|-----------|
| _____ | 1 | 1000 | _____ | _____ | _____ | _____ | Pass/Fail |
| _____ | 2 | 1000 | _____ | _____ | _____ | _____ | Pass/Fail |
| ... | ... | ... | ... | ... | ... | ... | ... |

**Critérios de Aprovação:**
- Média: 99.5 < M < 100.5
- Desvio padrão: 6.9 < σ < 7.3
- z-score: |z| < 1.96
- χ²: p > 0.05

---

## 🔗 Conexão com T.R.I.

### Implementado

| Aspecto PEAR | Implementação T.R.I. | Status |
|--------------|---------------------|--------|
| Taxa 1000 Hz | Timer hardware ESP32 | ✅ |
| Trials 200 bits | Configurável | ✅ |
| Protocolo tripolar | HI/LO/BL/CAL/SV | ✅ |
| z-score automático | `analise_dados.py` | ✅ |
| χ² test | `validar_aleatoriedade.py` | ✅ |
| Runs test | `validar_aleatoriedade.py` | ✅ |
| Autocorrelação | Implementar | ⏳ |
| Espectro FFT | Implementar | ⏳ |

### Programa de Análise (STAT)

O artigo inclui código fonte em C no Apêndice A. Funcionalidades:
- Estatísticas descritivas (média, min, max, contagens)
- z-scores e t-scores
- Skew e kurtosis padronizados
- Chi-quadrado com 8 e 16 graus de liberdade
- Tabelas completas de contagem

**Equivalente T.R.I.:** `analise_dados.py` + `validar_aleatoriedade.py`

---

## 💬 Citações Fundamentais

> "Statistical anomalies in the interaction of human operators with microelectronic random event generators (REGs) can be credibly established **only after** the equipment, protocols, and analytical methods have been demonstrated to be free of any consequential irregularities, biases, or artifacts."

> "Given the controversial nature of the claimed phenomena, their profound pragmatic implications, and the **low signal to noise ratio** that is typical of such experiments, exceptional care is required."

> "Beyond these technical safeguards, the experimental protocols are invariably 'tripolar' in format... This design provides the **ultimate control** against physical artifact."

---

## 📥 Como Acessar

1. **PDF:** https://icrl.org/papers/ (cadastro gratuito)
2. **TXT disponível:** [txts/03 - REG Qualification Calibration Analysis.txt](../../../fontes/ciencia/local/pear/txts/03%20-%20REG%20Qualification%20Calibration%20Analysis.txt)

---

*Referência enriquecida em 22 de janeiro de 2026 — Conteúdo extraído do Technical Note PEAR 89001*
