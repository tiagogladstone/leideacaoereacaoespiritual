# 🔬 Projeto: Lei de Ação e Reação Espiritual
## Detector T.R.I. (Teoria da Ressonância Intencional)

[![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-yellow)]()
[![Fase](https://img.shields.io/badge/Fase-Pesquisa%20%26%20Hardware-blue)]()
[![Base Científica](https://img.shields.io/badge/Base-PEAR%20Princeton-green)]()

---

## 📖 Visão Geral

Este projeto propõe a construção de um **detector de interação consciência-matéria** baseado na **Teoria da Ressonância Intencional (T.R.I.)**, fundamentado em 30 anos de pesquisa do laboratório **PEAR (Princeton Engineering Anomalies Research)**.

**Objetivo:** Criar um dispositivo experimental que detecte correlações estatísticas entre intenção humana (ou outras fontes de "vontade") e o comportamento de um gerador de números verdadeiramente aleatórios (TRNG).

---

## 🎯 A Teoria em Uma Frase

> *"A consciência não é produto do cérebro — é um campo fundamental que pode interagir com sistemas físicos através de modulação de probabilidades quânticas."*

### A Fórmula T.R.I.

```
I = V × F

Onde:
- I = Interação mensurável (desvio estatístico)
- V = Vontade/Intenção aplicada  
- F = Permeabilidade do meio (Fator de Fabilidade)
```

**Refinamento baseado em PEAR:**
```
I = (Vc × Ui × R) × Fp × T

- Vc = Vontade consciente
- Ui = Processamento inconsciente
- R  = Ressonância (operador-contexto)
- Fp = Permeabilidade (fonte aleatória)
- T  = Acumulação temporal
```

---

## 📊 Base Científica

### PEAR Lab (Princeton, 1979-2007)
- **2.5+ milhões de trials** experimentais
- **Effect size:** ~10⁻⁴ (consistente e replicável)
- **Significância estatística:** Z > 7σ (p ≈ 3.5 × 10⁻¹³)
- **Meta-análise:** 832 estudos por 68 pesquisadores independentes

### Descobertas Principais PEAR Relevantes:
| Descoberta | Implicação para o Projeto |
|------------|---------------------------|
| Fontes pseudoaleatórias = zero efeito | TRNG quântico/térmico é **obrigatório** |
| Efeito não diminui com distância | Não-localidade confirmada |
| Casais "bonded" = 7× mais efeito | Ressonância é multiplicador crítico |
| Emoção > Intenção pura | Estado emocional importa mais que foco |
| Inconsciente > Consciente | O "caminho" do efeito é subliminar |

---

## 🛠️ Hardware do Projeto

### Componentes Principais

| Componente | Função | Status |
|------------|--------|--------|
| ESP32 DevKit V1 | Microcontrolador dual-core | ✅ Definido |
| BC547 (×2) | TRNG por avalanche de elétrons | ✅ Definido |
| LM358/LM386 | Amplificação do sinal | ✅ Definido |
| Caixa metálica | Gaiola de Faraday | ✅ Definido |
| Bobina 7.83Hz | Ressonância Schumann | ✅ Definido |

### Arquitetura do Sistema

```
┌─────────────────────────────────────────────────────────┐
│                    GAIOLA DE FARADAY                     │
│  ┌─────────────────────────────────────────────────┐    │
│  │                                                  │    │
│  │   ┌──────────┐     ┌──────────┐    ┌────────┐  │    │
│  │   │  BC547   │────▶│  LM358   │───▶│ ESP32  │  │    │
│  │   │  TRNG    │     │   AMP    │    │        │  │    │
│  │   └──────────┘     └──────────┘    └────┬───┘  │    │
│  │                                          │      │    │
│  │   ┌──────────────────────────────────────┘      │    │
│  │   │                                             │    │
│  │   ▼                                             │    │
│  │  WiFi ──────────────────────────────────────────┼────┼──▶ Servidor
│  │                                                  │    │
│  │   ◎ Bobina Schumann (7.83 Hz)                   │    │
│  │                                                  │    │
│  └─────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

### Orçamento Estimado
- **Total:** ~R$ 460
- Componentes principais: ~R$ 250
- Estrutura e blindagem: ~R$ 150
- Ferramentas e diversos: ~R$ 60

---

## 📁 Estrutura do Projeto

```
docs/
├── 1 - Reflexao.md                    # Origem filosófica do projeto
├── 2 - Lei de Ação e Reação.md        # Fundamentos teóricos
├── 2.1 - Melhoria.md                  # Refinamentos da teoria
├── 3 - Teoria da Ressonância Intencional.md  # T.R.I. completa
├── 4 - Experimento.md                 # Protocolos experimentais
├── 5 - Equipamento.md                 # Design de engenharia
├── 6 - Projeto Tecnico/               # Especificações técnicas
│   ├── README.md
│   ├── V1 - Hardware.md
│   ├── V1 - Software.md
│   ├── V1 - Setup.md
│   ├── Manual de montagem.md
│   ├── Troubleshooting.md
│   ├── Lista de Equipamentos.md
│   ├── Controle de Compras.csv
│   └── scripts/
│       ├── analise_dados.py
│       ├── gerar_prova.py
│       └── reg_server.py
├── 7 - Referências Científicas/       # Base PEAR (30 anos de dados)
│   ├── 1 - PEAR (Princeton).md
│   ├── README.md
│   └── Artigos/
│       ├── pdfs/                      # 10 PDFs originais
│       └── txts/                      # Conteúdo extraído (7.749 linhas)
├── 8 - Análise Cruzada T.R.I. x PEAR.md  # Validação científica
└── 9 - Revisão Estratégica do Projeto.md # Ajustes pós-pesquisa PEAR
```

---

## 🧪 Experimentos Planejados

### Experimento 1: Testando V (Vontade)
- **Objetivo:** Correlacionar desvio estatístico com presença de intenção
- **Método:** Comparar TRNG com/sem operador focado
- **Métrica:** Desvio da média 50/50

### Experimento 2: Testando F (Permeabilidade)
- **Objetivo:** Verificar se ambiente preparado aumenta efeito
- **Variáveis:** Gaiola de Faraday, Schumann, estado meditativo
- **Controle:** Mesmo operador, diferentes condições

### Experimento 3: Curva de Decaimento
- **Objetivo:** Medir "custo entrópico" da interação
- **Hipótese:** Efeito diminui com tempo (fadiga da fonte)
- **Análise:** Plotar curva de decaimento energético

---

## 📈 Métricas e Expectativas

Baseado nos dados PEAR (28 anos):

| Métrica | Valor Esperado |
|---------|----------------|
| Effect size | ~10⁻⁴ bits/bit |
| Trials para significância | >100.000 |
| Tempo para resultados | Semanas a meses |
| % sessões "positivas" | 52-57% (vs 50% chance) |

**Importante:** Resultados individuais são tipicamente indistinguíveis de ruído. A significância emerge da **acumulação estatística**.

---

## 🚀 Roadmap

- [x] Pesquisa teórica inicial
- [x] Formulação da T.R.I.
- [x] Levantamento de literatura PEAR (30 anos, 7.749 linhas)
- [x] Análise cruzada T.R.I. × PEAR
- [x] **Revisão estratégica do projeto** *(novo)*
- [ ] Ajustes de hardware (1000 Hz, RTC, SD Card)
- [ ] Aquisição de componentes
- [ ] Montagem do hardware V1
- [ ] Calibração do TRNG (1M+ bits)
- [ ] Experimentos piloto (sala vazia, Schumann on/off)
- [ ] Coleta formal (3-6 meses contínuos)
- [ ] Análise estatística
- [ ] Publicação de resultados

### ⚠️ Mudanças Críticas Identificadas (Dez/2025)

| Mudança | Antes | Depois |
|---------|-------|--------|
| Taxa de amostragem | 100 Hz | **1000 Hz** |
| Modo de operação | Sessões isoladas | **Coleta 24/7** |
| Expectativa temporal | Horas | **Semanas/Meses** |
| Feedback ao operador | Tempo real | **Pós-sessão (cego)** |
| Diferencial do projeto | Replicar PEAR | **"Sala vazia" + comunicação** |

> Ver documento completo: `docs/9 - Revisão Estratégica do Projeto.md`

---

## 📚 Referências Principais

1. **Jahn, R.G. & Dunne, B.J.** (1987). *Margins of Reality: The Role of Consciousness in the Physical World*
2. **PEAR Lab** (1997). *Correlations of Random Binary Sequences with Pre-Stated Operator Intention: A Review of a 12-Year Program*
3. **Nelson, R.D. et al.** (1996). *FieldREG Anomalies in Group Situations*
4. **Radin, D.I. & Nelson, R.D.** (1989). *Evidence for Consciousness-Related Anomalies in Random Physical Systems*
5. **Dunne, B.J.** (2004). *A Modular Model of Mind/Matter Manifestations (M5)*

---

## ⚠️ Disclaimer

Este é um projeto **experimental e exploratório**. Os fenômenos investigados são controversos na ciência mainstream. O objetivo é aplicar metodologia rigorosa a questões tradicionalmente relegadas ao misticismo.

**Não prometemos:**
- Comunicação com entidades
- Resultados garantidos
- Prova definitiva de fenômenos paranormais

**Prometemos:**
- Metodologia científica rigorosa
- Transparência nos dados
- Análise estatística honesta

---

## 👤 Autor

**Tiago Gladstone**

---

## 📄 Licença

Este projeto é de natureza educacional e experimental. Documentação disponível para estudo e replicação.

---

*"O universo começa a parecer mais com um grande pensamento do que com uma grande máquina."*  
— James Jeans, físico
