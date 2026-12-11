# 🔬 REG-Schumann V2 — Projeto Técnico

**Receptor de Entropia Guiada com Ressonância Schumann**

Detector de anomalias estatísticas baseado na metodologia PEAR (Princeton Engineering Anomalies Research) e na Teoria da Ressonância Intencional (T.R.I.).

---

## 📋 Ordem de Leitura Recomendada

| Etapa | Documento | O que você vai fazer |
|-------|-----------|----------------------|
| 1️⃣ | [Lista de Equipamentos.md](./Lista%20de%20Equipamentos.md) | Comprar todos os componentes |
| 2️⃣ | [V1 - Hardware.md](./V1%20-%20Hardware.md) | Entender os 3 blocos do circuito |
| 3️⃣ | [Manual de montagem.md](./Manual%20de%20montagem.md) | Montar fisicamente (passo-a-passo) |
| 4️⃣ | [V1 - Software.md](./V1%20-%20Software.md) | Programar o ESP32 (firmware v2.0) |
| 5️⃣ | [V1 - Setup.md](./V1%20-%20Setup.md) | Calibrar o hardware e analisar dados |
| 🛠️ | [Troubleshooting.md](./Troubleshooting.md) | Resolver problemas comuns |

---

## 🔄 Fluxo Completo End-to-End

### Diagrama do Sistema

```
┌─────────────────────────────────────────────────────────────────────┐
│                         HARDWARE (Caixa de Faraday)                 │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐             │
│  │ BOBINA 7.83Hz│   │ BC547 TRNG   │   │ RTC DS3231   │             │
│  │ (Schumann)   │   │ (Avalanche)  │   │ (Timestamp)  │             │
│  └──────┬───────┘   └──────┬───────┘   └──────┬───────┘             │
│         │                  │                  │                     │
│         ▼                  ▼                  ▼                     │
│  ┌─────────────────────────────────────────────────────┐            │
│  │                    ESP32 DevKit V1                  │            │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  │            │
│  │  │   Core 0    │  │   Core 1    │  │  SD Card    │  │            │
│  │  │ Timer 7.83Hz│  │ Timer 1kHz  │  │  Logging    │  │            │
│  │  │   (DAC)     │  │   (ADC)     │  │             │  │            │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  │            │
│  └─────────────────────────────────────────────────────┘            │
│                            │ Wi-Fi UDP                              │
└────────────────────────────┼────────────────────────────────────────┘
                             │
                             ▼
┌────────────────────────────────────────────────────────────────────┐
│                         SOFTWARE (PC)                              │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                     reg_server.py                            │  │
│  │  • Recebe UDP porta 4210                                     │  │
│  │  • Envia comandos: HI, LO, BL, CAL, SV                       │  │
│  │  • Salva CSV com timestamp                                   │  │
│  └──────────────────────────┬───────────────────────────────────┘  │
│                             │                                      │
│                             ▼                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                   analise_dados.py                           │  │
│  │  • Carrega CSV                                               │  │
│  │  • Calcula Z-scores por condição (HI/LO/BL)                  │  │
│  │  • Gera gráficos e relatórios                                │  │
│  └──────────────────────────┬───────────────────────────────────┘  │
│                             │                                      │
│                             ▼                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                   validar_aleatoriedade.py                   │  │
│  │  • 7 testes NIST SP 800-22                                   │  │
│  │  • Valida hardware antes de experimentos                     │  │
│  └──────────────────────────┬───────────────────────────────────┘  │
│                             │                                      │
│                             ▼                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                     gerar_prova.py                           │  │
│  │  • Hash SHA-256 da intenção                                  │  │
│  │  • Prova criptográfica de pré-registro                       │  │
│  └──────────────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────────┘
```

### Sequência de Operação

```
1. INICIALIZAÇÃO
   ├── Ligar ESP32
   ├── Conectar Wi-Fi
   ├── Sincronizar RTC
   └── Iniciar reg_server.py

2. CALIBRAÇÃO (Fase 0)
   ├── Enviar comando CAL
   ├── Coletar 24-48h de dados
   ├── Rodar validar_aleatoriedade.py
   └── Verificar: média ~100, σ ~7.07

3. SESSÃO EXPERIMENTAL (Fase 2)
   ├── Preencher checklist pré-sessão
   ├── Registrar intenção (gerar_prova.py)
   ├── Executar série tripolar:
   │   ├── HI (50 trials) → Intenção de aumentar
   │   ├── LO (50 trials) → Intenção de diminuir
   │   └── BL (50 trials) → Baseline
   ├── Enviar SV para salvar no SD
   └── Documentar observações

4. ANÁLISE (Fase 3)
   ├── Rodar analise_dados.py
   ├── Verificar Z-scores por condição
   ├── Comparar HI-LO
   └── Acumular para análise de longo prazo
```

---

## 🧩 Arquitetura do Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                    CAIXA DE FARADAY (Alumínio)              │
│  ┌─────────────────┐    ┌─────────────────┐                 │
│  │  BOBINA 7.83Hz  │    │  SENSOR TRNG    │                 │
│  │  (Schumann)     │    │  (BC547 Reverso)│                 │
│  └────────┬────────┘    └────────┬────────┘                 │
│           │                      │                          │
│           ▼                      ▼                          │
│  ┌─────────────────────────────────────────┐                │
│  │              ESP32 (Dual Core)          │                │
│  │  Core 0: Timer0 → DAC 7.83Hz            │                │
│  │  Core 1: Timer1 → ADC 1000Hz + UDP      │                │
│  └─────────────────────────────────────────┘                │
│           │                      │                          │
│           ▼                      ▼                          │
│  ┌─────────────┐        ┌─────────────────┐                 │
│  │ RTC DS3231  │        │  SD Card SPI    │                 │
│  │ (Timestamp) │        │  (Logging 24/7) │                 │
│  └─────────────┘        └─────────────────┘                 │
│                         │ Wi-Fi                             │
└─────────────────────────┼───────────────────────────────────┘
                          │
                          ▼
              ┌───────────────────────┐
              │  PC (Python Server)   │
              │  - Recebe UDP 4210    │
              │  - Salva CSV          │
              │  - Analisa Z-Score    │
              │  - Valida NIST        │
              └───────────────────────┘
```

---

## 📁 Estrutura de Arquivos

```
3-aparelho-reg-v1/
├── README.md                  ← Você está aqui
├── Lista de Equipamentos.md   ← BOM (Bill of Materials)
├── V1 - Hardware.md           ← Esquemático lógico
├── V1 - Software.md           ← Firmware ESP32 v2.0 + Python
├── V1 - Setup.md              ← Calibração e análise
├── Manual de montagem.md      ← Passo-a-passo físico
├── Troubleshooting.md         ← Resolução de problemas
├── Controle de Compras.csv    ← Rastreamento de aquisições
├── otimizacao-do-fator-f.md   ← Otimização do Fator F (era docs/5)
└── scripts/
    └── reg_server.py          ← Servidor UDP v2.0 (aposentar na T-066)
```

Desde 11/dez/2026: `validar_aleatoriedade.py` está em `analises/`; `analise_dados.py` e `gerar_prova.py` estão aposentados em `historico/codigo-aposentado/`.

---

## ⚡ Especificações Técnicas

| Parâmetro | Valor | Referência PEAR |
|-----------|-------|-----------------|
| Microcontrolador | ESP32 WROOM-32 | — |
| Frequência Schumann | 7.83 Hz (DAC senoidal) | — |
| Sensor de Entropia | BC547 em Avalanche | Diodo de ruído |
| Tensão de Avalanche | 12-14V (via MT3608) | — |
| **Taxa de Amostragem** | **1000 Hz** | **1000 Hz ✓** |
| **Trial Size** | **200 bits** | **200 bits ✓** |
| **Protocolo** | **Tripolar (HI/LO/BL)** | **Tripolar ✓** |
| Comunicação | Wi-Fi UDP 4210 | — |
| Blindagem | Gaiola de Faraday | ✓ |
| Timestamp | RTC DS3231 | ✓ |
| Logging Offline | SD Card SPI | ✓ |

---

## 🎯 Objetivo do Experimento

Replicar parcialmente os resultados do PEAR (Princeton), detectando correlações estatísticas entre:

1. **Intenção humana direcionada** (protocolo tripolar HI/LO/BL)
2. **Desvios na distribuição do TRNG** (Z-scores acumulados)

### Métricas de Sucesso (Baseadas no PEAR 12-Year)

| Métrica | Valor PEAR | Meta T.R.I. |
|---------|------------|-------------|
| Z-score HI-LO | 3.809 | > 2.0 |
| P-value | 6.99×10⁻⁵ | < 0.05 |
| Effect size | ~10⁻⁴ | Detectável |
| Trials necessários | 2.5M | 100k+ |

---

## ⚠️ Expectativas Realistas

> "Although the absolute effect sizes are quite small, of the order of 10⁻⁴ bits deviation per bit processed, over the huge databases accumulated the composite effect exceeds 7σ."
> — PEAR 12-Year Review

### Tempo Estimado para Resultados

| Trials | Tempo (~1000 Hz) | Z esperado | Significância |
|--------|------------------|------------|---------------|
| 1.000 | 3 minutos | ~0.04 | Nenhuma |
| 10.000 | 30 minutos | ~0.13 | Nenhuma |
| 100.000 | 5 horas | ~0.42 | Marginal |
| 1.000.000 | 55 horas | ~1.3 | Emergindo |
| 10.000.000 | 23 dias | ~4.2 | **Significativo** |

---

## 📜 Licença

Este projeto é experimental e de código aberto. Use, modifique e distribua livremente, mas cite a fonte.

**Autor:** Tiago Gladstone  
**Versão:** 2.0  
**Última atualização:** 22 de janeiro de 2026  
**Data:** Dezembro 2024
