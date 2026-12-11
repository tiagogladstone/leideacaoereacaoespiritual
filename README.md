<p align="center">
  <img src="https://img.shields.io/badge/🔬_Projeto-T.R.I._Detector-8B5CF6?style=for-the-badge" alt="T.R.I. Detector"/>
</p>

<h1 align="center">
  🧠 A Consciência Afeta a Matéria?
</h1>

<h3 align="center">
  <em>Um projeto open-source para investigar cientificamente a interação mente-matéria</em>
</h3>

<p align="center">
  <a href="#-o-que-é-este-projeto">O que é</a> •
  <a href="#-por-que-isso-importa">Por que importa</a> •
  <a href="#-a-ciência-por-trás">A ciência</a> •
  <a href="#-como-funciona">Como funciona</a> •
  <a href="#-como-participar">Participe</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Base_Científica-PEAR_Princeton-green?style=flat-square"/>
  <img src="https://img.shields.io/badge/Dados-2.5M+_trials-blue?style=flat-square"/>
  <img src="https://img.shields.io/badge/Significância-7σ_(p≈10⁻¹³)-orange?style=flat-square"/>
  <img src="https://img.shields.io/badge/Status-Em_Desenvolvimento-yellow?style=flat-square"/>
</p>

---

## 🎯 O Que É Este Projeto?

**Este projeto constrói um detector experimental para investigar se a consciência humana pode influenciar sistemas físicos aleatórios.**

Não é misticismo. Não é pseudociência. É a **replicação rigorosa** de 28 anos de experimentos do **PEAR Lab da Universidade de Princeton**, que encontrou evidências estatísticas de que a mente pode afetar geradores de números aleatórios.

> *"Correlações fortes entre a saída de processos binários aleatórios e as intenções pré-declaradas de operadores humanos foram estabelecidas ao longo de um programa experimental de 12 anos."*  
> — Jahn et al., Journal of Scientific Exploration, 1997

---

## ❓ Por Que Isso Importa?

### Se for verdade, muda tudo:

| Campo | Implicação |
|-------|------------|
| **Física** | A consciência pode ser uma variável fundamental, não emergente |
| **Neurociência** | O cérebro pode ser um receptor, não apenas um gerador |
| **Medicina** | Efeito placebo e intenção terapêutica ganham base física |
| **Tecnologia** | Interfaces mente-máquina além do neurológico |
| **Filosofia** | Materialismo estrito precisa de revisão |

### O problema atual:

A ciência mainstream **ignora** esses dados porque:
- O efeito é muito pequeno (~0.01%)
- Parece violar a física clássica
- Não há teoria aceita que explique

**Mas os dados existem.** E este projeto visa replicá-los de forma independente.

---

## 📊 A Ciência Por Trás

### PEAR Lab — Princeton Engineering Anomalies Research (1979-2007)

O laboratório PEAR, fundado pelo **Prof. Robert Jahn** (ex-Reitor de Engenharia de Princeton), conduziu um dos programas de pesquisa mais rigorosos sobre interação mente-matéria:

| Métrica | Valor |
|---------|-------|
| **Duração** | 28 anos |
| **Trials coletados** | 2.497.200+ |
| **Operadores** | 91 indivíduos |
| **Pesquisadores independentes** | 68 |
| **Estudos na meta-análise** | 832 |
| **Significância estatística** | z = 7.0σ |
| **Probabilidade de ser acaso** | p ≈ 3.5 × 10⁻¹³ |

### O que eles descobriram:

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│   OPERADOR HUMANO                    GERADOR ALEATÓRIO          │
│                                                                 │
│   "Aumente os números"  ───────────▶  Média: 100.026           │
│                                       (esperado: 100.000)       │
│                                                                 │
│   "Diminua os números"  ───────────▶  Média: 99.984            │
│                                       (esperado: 100.000)       │
│                                                                 │
│   Sem intenção (controle) ─────────▶  Média: 100.002           │
│                                       ✓ Normal                  │
│                                                                 │
│   DIFERENÇA HI-LO: 0.042 bits                                   │
│   Z-SCORE: 3.809 (p = 0.00007)                                  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### ⚠️ Descoberta Crítica:

> **Fontes pseudoaleatórias (algoritmos) produzem ZERO efeito.**  
> Apenas geradores com fonte física verdadeiramente aleatória funcionam.

Isso sugere que o fenômeno interage com a **indeterminação quântica**, não com processamento de informação.

---

## 🔬 Como Funciona o Detector T.R.I.

### Teoria da Ressonância Intencional

```
I = V × F

Onde:
• I = Interação mensurável (desvio estatístico)
• V = Vontade/Intenção aplicada
• F = Permeabilidade do sistema (quão "aberto" ao efeito)
```

### O Hardware

```
┌──────────────────────────────────────────────────────────┐
│                  GAIOLA DE FARADAY                       │
│                                                          │
│   ┌──────────┐    ┌──────────┐    ┌──────────┐          │
│   │ TRANSISTOR│───▶│AMPLIFICADOR│───▶│  ESP32   │          │
│   │  BC547    │    │  OP-AMP   │    │ 1000 Hz  │          │
│   │ (AVALANCHE)│    │           │    │          │          │
│   └──────────┘    └──────────┘    └────┬─────┘          │
│                                         │                │
│   ◎ Bobina Schumann 7.83 Hz            │                │
│                                         ▼                │
│                                    WiFi/SD Card          │
└──────────────────────────────────────────────────────────┘
```

**Princípio:** O transistor BC547 em modo avalanche gera ruído quântico verdadeiro (elétrons tunelando pela junção). Esse ruído é convertido em bits aleatórios a 1000 Hz. A análise estatística de milhões de bits revela desvios correlacionados com intenção.

### Custo Total: ~R$ 460

| Componente | Preço |
|------------|-------|
| ESP32 DevKit | R$ 50 |
| Eletrônicos | R$ 80 |
| Caixa metálica (Faraday) | R$ 80 |
| Bobina Schumann | R$ 50 |
| Diversos | R$ 200 |

---

## 📁 O Que Você Encontra Aqui

```
docs/                    o caminho do leitor, em ordem
├── 1-teoria/            a Lei de Ação e Reação Espiritual e a T.R.I.
├── 2-experimento/       protocolo tripolar do REG v1 (jan/2026)
├── 3-aparelho-reg-v1/   hardware, firmware, montagem e compras
└── 4-referencias/       15 artigos do PEAR resumidos

plano/       Plano Mestre e Backlog: o que está vivo
pesquisa/    pensadores, interseções e pesquisas históricas
fontes/      acervo por área (fichas e textos em domínio público)
analises/    código de análise
testes/      testes dos agentes
historico/   documentos originais, diagnósticos e código aposentado
```

---

## 🚀 Roadmap

- [x] ✅ Pesquisa teórica e formulação da T.R.I.
- [x] ✅ Análise completa da literatura PEAR (28 anos)
- [x] ✅ Design de hardware v2.0 (1000 Hz, RTC, SD Card)
- [x] ✅ Firmware ESP32 otimizado
- [ ] 🔄 Aquisição de componentes
- [ ] ⏳ Montagem e calibração
- [ ] ⏳ Experimentos piloto (sala vazia, Schumann on/off)
- [ ] ⏳ Coleta formal (3-6 meses contínuos)
- [ ] ⏳ Publicação de resultados

---

## 🤝 Como Participar

### 👨‍🔬 Pesquisadores
- Revise a metodologia em `docs/2-experimento/protocolo-tripolar-reg-v1.md`
- Sugira melhorias nos protocolos
- Replique o experimento independentemente

### 🔧 Makers/Engenheiros
- Construa seu próprio detector
- Melhore o design de hardware
- Contribua com código

### 💰 Apoiadores
- Financie componentes
- Ajude a divulgar o projeto

### 📧 Entre em Contato
**Tiago Gladstone**  
[Abrir Issue](../../issues) | [Discussões](../../discussions)

---

## 📚 Referências Científicas Principais

1. **Jahn & Dunne** (1987). *Margins of Reality: The Role of Consciousness in the Physical World*
2. **PEAR Lab** (1997). *Correlations of Random Binary Sequences: A 12-Year Program Review*
3. **Radin & Nelson** (1989). *Evidence for Consciousness-Related Anomalies in Random Physical Systems*
4. **Nelson et al.** (1996). *FieldREG Anomalies in Group Situations*

> 📖 Veja todos os 15 artigos catalogados em `docs/4-referencias/`

---

## ⚠️ Nota Importante

Este é um projeto **experimental e exploratório**. Os fenômenos investigados são controversos.

**O que este projeto NÃO é:**
- ❌ Promessa de comunicação com entidades
- ❌ Prova de fenômenos paranormais
- ❌ Pseudociência ou misticismo

**O que este projeto É:**
- ✅ Replicação científica de experimentos publicados
- ✅ Metodologia rigorosa e transparente
- ✅ Dados abertos para verificação independente
- ✅ Investigação honesta de uma questão legítima

---

<p align="center">
  <em>"O universo começa a parecer mais com um grande pensamento do que com uma grande máquina."</em><br/>
  — Sir James Jeans, Físico (1930)
</p>

<p align="center">
  <strong>⭐ Se este projeto te interessa, deixe uma estrela!</strong>
</p>

---

<details>
<summary><strong>📊 Detalhes Técnicos Completos</strong></summary>

### Especificações do Detector T.R.I. v2.0

| Parâmetro | Valor | Justificativa |
|-----------|-------|---------------|
| Taxa de amostragem | 1000 Hz | Padrão PEAR |
| Bits por trial | 200 | Padrão PEAR |
| Média esperada | 100.000 | Binomial n=200, p=0.5 |
| Desvio padrão | 7.07 | √(npq) |
| Fonte de ruído | BC547 avalanche | Ruído quântico verdadeiro |
| Blindagem | Gaiola de Faraday | Isolamento EMI |
| Relógio | RTC DS3231 | Timestamps precisos |
| Armazenamento | SD Card | Coleta 24/7 autônoma |
| Processador | ESP32 dual-core | Core 0: Schumann, Core 1: Sampling |

### Effect Size Esperado

Baseado em PEAR (28 anos de dados):
- **Por bit:** ~10⁻⁴ bits de desvio
- **Por 1000 trials:** ~0.042 bits
- **Trials para p<0.05:** ~100.000+
- **Tempo para significância:** Semanas a meses

### Protocolo Tripolar

| Condição | Código | Intenção |
|----------|--------|----------|
| High | HI | Aumentar média |
| Low | LO | Diminuir média |
| Baseline | BL | Sem intenção |
| Calibração | CAL | Sem operador |
| Save | SV | Gravar dados |

</details>

---

<p align="center">
  <sub>Licença: Documentação aberta para estudo e replicação</sub>
</p>
