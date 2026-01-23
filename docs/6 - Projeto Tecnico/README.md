# 🔬 REG-Schumann V1 — Projeto Técnico

**Receptor de Entropia Guiada com Ressonância Schumann**

Este é o projeto de hardware e software para construir um detector de anomalias estatísticas baseado na teoria da "Lei de Ação e Reação Espiritual" ($I = V \times F$).

---

## 📋 Ordem de Leitura Recomendada

| Etapa | Documento | O que você vai fazer |
|-------|-----------|----------------------|
| 1️⃣ | [Lista de Equipamentos.md](./Lista%20de%20Equipamentos.md) | Comprar todos os componentes |
| 2️⃣ | [V1 - Hardware.md](./V1%20-%20Hardware.md) | Entender os 3 blocos do circuito |
| 3️⃣ | [Manual de montagem.md](./Manual%20de%20montagem.md) | Montar fisicamente (passo-a-passo) |
| 4️⃣ | [V1 - Software.md](./V1%20-%20Software.md) | Programar o ESP32 e o servidor Python |
| 5️⃣ | [V1 - Setup.md](./V1%20-%20Setup.md) | Calibrar o hardware e analisar dados |
| 🛠️ | [Troubleshooting.md](./Troubleshooting.md) | Resolver problemas comuns |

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
│  │  Core 0: Gera Onda DAC 7.83Hz           │                │
│  │  Core 1: Lê ADC + Envia UDP             │                │
│  └─────────────────────────────────────────┘                │
│                         │ Wi-Fi                             │
└─────────────────────────┼───────────────────────────────────┘
                          │
                          ▼
              ┌───────────────────────┐
              │  PC (Python Server)   │
              │  - Recebe UDP         │
              │  - Salva CSV          │
              │  - Analisa Z-Score    │
              └───────────────────────┘
```

---

## 📁 Estrutura de Arquivos

```
6 - Projeto Tecnico/
├── README.md                  ← Você está aqui
├── Lista de Equipamentos.md   ← BOM (Bill of Materials)
├── V1 - Hardware.md           ← Esquemático lógico
├── V1 - Software.md           ← Código ESP32 + Python
├── V1 - Setup.md              ← Calibração e análise
├── Manual de montagem.md      ← Passo-a-passo físico
├── Troubleshooting.md         ← Resolução de problemas
└── scripts/
    ├── reg_server.py          ← Servidor UDP
    ├── analise_dados.py       ← Análise estatística
    └── gerar_prova.py         ← Hash criptográfico
```

---

## ⚡ Especificações Técnicas Resumidas

| Parâmetro | Valor |
|-----------|-------|
| Microcontrolador | ESP32 WROOM-32 |
| Frequência Schumann | 7.83 Hz (DAC senoidal) |
| Sensor de Entropia | BC547 em Avalanche Reversa |
| Tensão de Avalanche | 12-14V (via MT3608) |
| Taxa de Amostragem | ~10.000 amostras/s |
| Comunicação | Wi-Fi UDP (250 amostras/pacote) |
| Blindagem | Gaiola de Faraday (caixa alumínio) |

---

## 🎯 Objetivo do Experimento

Detectar se existe correlação estatística entre:
1. **Intenção humana direcionada** (registrada com hash criptográfico)
2. **Anomalias no gerador de números aleatórios** (desvios > 3σ)

Se os picos de anomalia coincidirem com os horários de intenção documentados via blockchain, teremos evidência de que a "Vontade" ($V$) afeta a matéria.

---

## 📜 Licença

Este projeto é experimental e de código aberto. Use, modifique e distribua livremente, mas cite a fonte.

**Autor:** Tiago Gladstone  
**Versão:** 1.0  
**Data:** Dezembro 2024
