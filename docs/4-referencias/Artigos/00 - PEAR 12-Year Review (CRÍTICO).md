# 📄 Correlations of Random Binary Sequences with Pre-Stated Operator Intention: A Review of a 12-Year Program

## Dados do Artigo

| Campo | Informação |
|-------|------------|
| **Título Original** | Correlations of Random Binary Sequences with Pre-Stated Operator Intention: A Review of a 12-Year Program |
| **Autores** | R. G. Jahn, B. J. Dunne, R. D. Nelson, Y. H. Dobyns, G. J. Bradish |
| **Ano** | 1997 |
| **Publicação** | Journal of Scientific Exploration, Vol. 11, No. 3, pp. 345-367 |
| **Link** | https://icrl.org/papers/ |

---

## ⭐ Relevância para o Projeto

**NÍVEL: ⭐⭐⭐ ABSOLUTAMENTE CRÍTICO**

Este é o artigo **mais importante** de todos porque:
- Resume **12 anos** de dados do PEAR
- **2.497.200 trials** analisados
- **91 operadores** diferentes
- Define o **effect size esperado** (~10⁻⁴)
- Prova que **fontes pseudoaleatórias NÃO funcionam**

---

## 📋 Resumo do Conteúdo

### Objetivo Principal
Apresentar e analisar o banco de dados completo de 12 anos de experimentos REG do PEAR, demonstrando correlações entre intenção humana e saída de processos binários aleatórios.

### Metodologia
- **91 operadores** individuais
- **522 séries** tripolar completas
- **2.497.200 trials** no experimento benchmark
- Múltiplos tipos de dispositivos (diodo, cascata mecânica, pseudoaleatório)
- Experimentos locais e remotos (distância e tempo)
- **Protocolo tripolar:** HI (aumentar), LO (diminuir), BL (baseline)

### Principais Descobertas

1. **Effect size de ~10⁻⁴ bits** de desvio por bit processado
2. **Z-score composto HI-LO = 3.809** (p = 6.99 × 10⁻⁵)
3. **Fontes verdadeiramente aleatórias:** z = 7.18 (p ≈ 3.5 × 10⁻¹³)
4. ⚠️ **Fontes pseudoaleatórias determinísticas: resultado NULO**
5. Diferenças significativas entre gêneros
6. Efeitos de posição serial
7. Efeitos remotos e off-time comparáveis aos locais

### Conclusão
> "Strong correlations between output distribution means of a variety of random binary processes and pre-stated intentions of some 100 individual human operators have been established over a 12-year experimental program."

---

## 📊 Dados Estatísticos Completos

### Resultados Globais

| Parâmetro | Valor |
|-----------|-------|
| **Total de trials (benchmark)** | 2.497.200 |
| **Total de operadores** | 91 |
| **Total de séries** | 522 |
| **Effect size (HI-LO)** | ~4.2 × 10⁻⁵ bits/bit |
| **Z-score HI** | 3.369 (p = 3.77 × 10⁻⁴) |
| **Z-score LO** | -2.016 (p = 0.0219) |
| **Z-score HI-LO** | 3.809 (p = 6.99 × 10⁻⁵) |
| **Z-score composto (todas exp.)** | 7.18 (p ≈ 3.5 × 10⁻¹³) |
| **Séries em direção intendida** | 56.9% |
| **Operadores em direção intendida** | 51.6% |

### Tabela de Experimentos por Tipo

| Experimento | Tipo | Nₛ | Nᵦ | zμ | eμ (×10⁵) |
|-------------|------|-----|-----|------|-----------|
| **DL** | Diodo Local | 522 | 3.35×10⁸ | **3.809** | 20.8±5.5 |
| **DR** | Diodo Remoto | 212 | 1.83×10⁸ | **2.214** | 16.4±7.4 |
| **MCL** | Cascata Mecânica Local | 87 | 4.07×10⁸ | **3.891** | 19.3±5.0 |
| **APL** | Algoritmo Pseudo Local | 396 | 1.58×10⁸ | **-0.646** ❌ | -5.1±7.9 |

### ⚠️ ALERTA CRÍTICO: Pseudoaleatório = ZERO Efeito

A linha **APL (Algorithmic Pseudo Local)** mostra z = -0.646, que é **estatisticamente nulo**.

Isso significa que:
- Fontes **determinísticas** (algoritmos) não produzem efeito
- O T.R.I. **DEVE** usar fonte de ruído físico verdadeiro
- BC547 avalanche é adequado ✅
- Random() de software NÃO funcionaria ❌

---

## 💬 Citações Importantes

> "Strong correlations between output distribution means of a variety of random binary processes and pre-stated intentions of some 100 individual human operators have been established over a 12-year experimental program."

> "Although the absolute effect sizes are quite small, of the order of 10⁻⁴ bits deviation per bit processed, over the huge databases accumulated the composite effect exceeds 7σ (p ≈ 3.5 × 10⁻¹³)."

> "Studies performed using fully deterministic pseudorandom sources, either hard-wired or algorithmic, yield null overall mean shifts, and display no other anomalous features."

---

## 🔗 Aplicação Direta no T.R.I.

### O que Este Artigo Confirma:

| Descoberta PEAR | Implicação T.R.I. |
|-----------------|-------------------|
| Effect size ~10⁻⁴ | Não espere resultados em sessão única |
| 2.5M trials para 7σ | Colete dados por semanas/meses |
| Pseudoaleatório = nulo | Use BC547 avalanche, não random() |
| Tripolar funciona | Use HI/LO/BL ✅ |
| Remoto funciona | Operador não precisa tocar equipamento |
| 52% direção correta | Maioria dos operadores tem algum efeito |

### Expectativas Realistas

Com **1000 trials** (3.3 minutos a 1000Hz):
- Effect size esperado: ~0.042 bits
- Desvio esperado: ~0.042/√1000 ≈ 0.0013σ
- **Impossível detectar em uma sessão**

Com **100.000 trials** (5.5 horas):
- Desvio esperado: ~0.13σ
- **Marginalmente detectável**

Com **1.000.000 trials** (55 horas):
- Desvio esperado: ~0.42σ
- **Detectável com análise cuidadosa**

### Conclusão Prática
> **O T.R.I. precisa acumular dados por semanas ou meses para ter significância estatística. Cada sessão individual não demonstrará nada por si só.**

---

## 📥 Como Acessar

1. Acesse https://icrl.org/papers/
2. Journal of Scientific Exploration archives
3. **Também disponível em:** [txts/04 - Correlations of Random Binary Sequences (12-Year Review).txt](../../../fontes/ciencia/local/pear/txts/04%20-%20Correlations%20of%20Random%20Binary%20Sequences%20(12-Year%20Review).txt)

---

## ✅ Checklist de Implementação no T.R.I.

Baseado neste artigo:

- [x] Fonte de ruído físico (não pseudoaleatório)
- [x] Taxa de 1000 Hz
- [x] Trials de 200 bits
- [x] Protocolo tripolar (HI/LO/BL)
- [x] Armazenamento para coleta contínua (SD Card)
- [x] Análise estatística com z-score
- [ ] Banco de dados de longo prazo (semanas)
- [ ] Análise por operador individual
- [ ] Comparação HI-LO (não apenas HI ou LO isolado)

---

*Referência crítica para o projeto T.R.I. — 22 de janeiro de 2026*
