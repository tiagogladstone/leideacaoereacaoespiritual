# 📄 FieldREG Anomalies in Group Situations

## Dados do Artigo

| Campo | Informação |
|-------|------------|
| **Título Original** | FieldREG Anomalies in Group Situations |
| **Autores** | R. D. Nelson, G. J. Bradish, Y. H. Dobyns, B. J. Dunne, R. G. Jahn |
| **Ano** | 1996 |
| **Publicação** | Journal of Scientific Exploration, Vol. 10, No. 1, pp. 111-141 |
| **Fonte** | PEAR Laboratory / ICRL |
| **Link** | https://icrl.org/papers/fieldreg-anomalies-in-group-situations |

---

## ⭐ Relevância para o Projeto

**NÍVEL: ⭐⭐⭐ CRÍTICO**

Este artigo é **fundamental** para o projeto T.R.I. porque demonstra:
- REG portátil em **situações de campo reais**
- Efeitos de **coesão grupal** na randomicidade
- Metodologia para experimentos **fora do laboratório**
- Probabilidade composta contra chance: **2 × 10⁻⁴**

---

## 📊 Resultados Estatísticos

### Dados Gerais
| Métrica | Valor |
|---------|-------|
| **Aplicações Formais** | 10 venues diferentes |
| **Probabilidade Composta** | 2 × 10⁻⁴ |
| **Effect Size Típico** | ~0.0003 Z/bit |
| **Effect Size Máximo** | ~0.0007 (CUUPS rituals) |

### Resultados por Aplicação

| Venue | Trials | p-value (Bonferroni) | Descrição |
|-------|--------|----------------------|-----------|
| ICRL I | 36,745 | 0.161 | Reunião administrativa |
| DMHI I | 9,922 | **0.027** | Discussão engajada (2h) |
| CUUPS I | 4,136 | 0.062 | Ritual pagão lua cheia |
| CUUPS II | 3,905 | **0.027** | Ritual pagão |
| Academy | 3,674 | **0.006** | **Mais extremo** |
| Humor Conf. | 4,825 | 0.105 | Conferência de humor |

### Descobertas Principais
1. **Ambientes "ressonantes"** (rituais, discussões engajadas) → desvios significativos
2. **Reuniões pragmáticas/mundanas** → comportamento próximo do acaso
3. **Sem correlação com intenção consciente** — participantes geralmente desconheciam o REG
4. Rituais de **lua cheia do grupo CUUPS** = efeitos mais fortes

---

## 🔧 Especificações Técnicas do Hardware

| Componente | Especificação |
|------------|---------------|
| **Encapsulamento** | Caixa de alumínio 5 × 7 × 2 polegadas |
| **Fonte de Ruído** | Microeletrônico (white noise) |
| **Amostragem** | 1000 vezes/segundo |
| **Anti-drift** | XOR em hardware |
| **Transmissão** | Serial para laptop |

### Especificações do Software

| Parâmetro | Valor |
|-----------|-------|
| **Trial Size** | 25 bytes = 200 amostras |
| **Esperança por Trial** | 100 |
| **Variância** | 50 |
| **Timestamp** | Índice a cada hora |
| **Marcação** | Function keys para eventos |

---

## 🔗 Conexão com Nosso Projeto

| Aspecto | FieldREG PEAR | Projeto T.R.I. |
|---------|---------------|----------------|
| **Portabilidade** | Caixa 5×7×2" | Caixa de alumínio similar |
| **Fonte de Ruído** | Microeletrônico | BC547 avalanche |
| **Amostragem** | 1000 Hz | 1000 Hz ✓ |
| **Trial Size** | 200 bits | 200 bits ✓ |
| **XOR Anti-drift** | Hardware | Hardware ✓ |
| **Ambiente** | Campo | Campo |
| **Comunicação** | Serial | Wi-Fi/UDP |
| **Múltiplos participantes** | Sim | Possível |

---

## 💬 Citações Importantes

> "The most extreme data segments from each of the ten applications, after appropriate correction for multiple sampling, compound to a collective probability against chance expectation of **2 × 10⁻⁴**."

> "High degrees of attention, intellectual cohesiveness, shared emotion, or other coherent qualities of the groups tend to correlate with the statistically unusual deviations from theoretical expectation."

> "If sustained over more extensive experiments, such effects could add credence to the concept of a **consciousness 'field'** as an agency for creating order in random physical processes."

---

## 💡 Implicações para T.R.I.

### Protocolo de Campo
- REG pode funcionar **passivamente** (sem intenção explícita)
- **Ambientes de coesão emocional** produzem maiores desvios
- Rituais, meditações, grupos engajados = melhores alvos

### Hardware Portátil
- Design compacto validado em campo
- XOR hardware é essencial para anti-drift
- Bateria + laptop = autonomia

### Análise Estatística
- Correção de Bonferroni para múltiplos testes
- χ² para variância entre segmentos
- Comparação obrigatória com controles

---

## 📝 Anotações de Campo

### Desafios Documentados
- Intrusão de outras pessoas
- Variáveis ambientais não-controláveis
- Definição subjetiva de "ressonância"

### Soluções Aplicadas
- Múltiplas aplicações para robustez estatística
- Reamostragem aleatória como controle
- Categorização a priori de venues

### Aplicações no Projeto T.R.I.
- Testar em grupos de meditação/oração
- Comparar rituais vs reuniões mundanas
- Documentar contexto emocional de cada sessão

---

*Referência atualizada em 22 de janeiro de 2026 — Conteúdo extraído do TXT original*
