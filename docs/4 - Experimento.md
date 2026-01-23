# 🧪 Protocolo Experimental T.R.I.

**Teoria da Ressonância Intencional — Guia de Experimentos**

Este documento define o protocolo formal de experimentação, baseado na metodologia PEAR (Princeton Engineering Anomalies Research) validada em 12 anos de pesquisa.

---

## 📋 Índice

1. [Fundamentos](#fundamentos)
2. [Protocolo Tripolar PEAR](#protocolo-tripolar-pear)
3. [Fases do Experimento](#fases-do-experimento)
4. [Checklist Pré-Sessão](#checklist-pré-sessão)
5. [Registro de Sessão](#registro-de-sessão)
6. [Critérios de Sucesso](#critérios-de-sucesso)
7. [Experimentos Propostos](#experimentos-propostos)

---

## Fundamentos

### O Equipamento: TRNG (True Random Number Generator)

Para medir a interação consciência-matéria, usamos um **TRNG** baseado em ruído de avalanche:

| Componente | Função |
|------------|--------|
| **BC547** | Transistor em modo avalanche reversa (~12V) |
| **Ruído físico** | Fonte de entropia verdadeira (não algorítmica) |
| **ESP32** | Amostragem a 1000 Hz |

### Por Que Não Pseudoaleatório?

> ⚠️ **CRÍTICO**: O estudo PEAR de 12 anos provou que fontes **pseudoaleatórias** (algoritmos) produzem **ZERO efeito**. Apenas fontes de ruído físico verdadeiro respondem à intenção.

| Fonte | Z-score | Efeito |
|-------|---------|--------|
| **Diodo/Avalanche** | 3.809 | ✅ Significativo |
| **Algoritmo** | -0.646 | ❌ Nulo |

### Effect Size Esperado

Baseado em 2.497.200 trials do PEAR:

| Métrica | Valor |
|---------|-------|
| **Effect size** | ~10⁻⁴ bits/bit |
| **Z-score HI-LO** | 3.809 |
| **P-value** | 6.99 × 10⁻⁵ |

**Implicação:** Resultados individuais serão imperceptíveis. A significância emerge apenas com **milhões de trials** acumulados.

---

## Protocolo Tripolar PEAR

### Os 5 Comandos

| Comando | Código | Descrição | Duração Típica |
|---------|--------|-----------|----------------|
| **HI** | `HI` | Intenção de AUMENTAR a média | 50-200 trials |
| **LO** | `LO` | Intenção de DIMINUIR a média | 50-200 trials |
| **BL** | `BL` | Baseline (sem intenção) | 50-200 trials |
| **CAL** | `CAL` | Calibração do hardware | 1000+ trials |
| **SV** | `SV` | Salvar sessão no SD Card | Instantâneo |

### Estrutura de Uma Série Tripolar

```
┌─────────────────────────────────────────────────────────────┐
│                    SÉRIE TRIPOLAR COMPLETA                  │
├─────────────────┬─────────────────┬─────────────────────────┤
│      HI         │       LO        │          BL             │
│   (50 trials)   │   (50 trials)   │      (50 trials)        │
│   Aumentar      │   Diminuir      │   Sem intenção          │
├─────────────────┴─────────────────┴─────────────────────────┤
│  Total: 150 trials × 200 bits = 30.000 bits por série       │
└─────────────────────────────────────────────────────────────┘
```

### Por Que Tripolar?

1. **HI-LO** é mais robusto que HI ou LO isolado
2. **BL** serve como controle interno
3. Elimina viés do operador (alternância forçada)
4. Permite análise diferencial (HI-BL, LO-BL, HI-LO)

---

## Fases do Experimento

### Fase 0: Calibração (OBRIGATÓRIA)

**Objetivo:** Validar que o hardware é verdadeiramente aleatório.

| Etapa | Ação | Duração | Critério |
|-------|------|---------|----------|
| 0.1 | Ligar equipamento | — | LEDs acendem |
| 0.2 | Enviar `CAL` | 24-48h | Acumular 1M+ bits |
| 0.3 | Rodar `validar_aleatoriedade.py` | 5 min | Todos os testes NIST passam |
| 0.4 | Verificar média | — | 99.5 < μ < 100.5 |
| 0.5 | Verificar σ | — | 6.8 < σ < 7.4 |

**Se falhar:** Verificar tensão de avalanche, conexões, interferência EM.

### Fase 1: Baseline Ambiental

**Objetivo:** Estabelecer o comportamento sem operador humano.

| Etapa | Ação | Duração |
|-------|------|---------|
| 1.1 | Equipamento em sala vazia | 24h |
| 1.2 | Nenhuma pessoa no ambiente | — |
| 1.3 | Registrar condições ambientais | — |

**Resultado esperado:** Z-scores dentro de ±2σ, sem padrões.

### Fase 2: Sessões com Operador

**Objetivo:** Detectar correlação entre intenção e desvios.

| Etapa | Ação | Duração |
|-------|------|---------|
| 2.1 | Operador entra no ambiente | — |
| 2.2 | 5 minutos de relaxamento/meditação | 5 min |
| 2.3 | Iniciar série tripolar (HI-LO-BL) | 15-30 min |
| 2.4 | Repetir séries conforme protocolo | — |
| 2.5 | Enviar `SV` para salvar | — |

### Fase 3: Análise

**Objetivo:** Verificar significância estatística.

| Análise | Ferramenta | Critério |
|---------|------------|----------|
| Z-score por condição | `analise_dados.py` | |Z| > 1.96 = p < 0.05 |
| Diferença HI-LO | Manual | Deve ser positiva |
| Comparação com BL | Manual | HI > BL > LO |
| Acumulado ao longo do tempo | Gráfico | Tendência consistente |

---

## Checklist Pré-Sessão

### Hardware
- [ ] ESP32 ligado e conectado ao Wi-Fi
- [ ] LED de heartbeat piscando
- [ ] `reg_server.py` rodando no PC
- [ ] Tensão de avalanche verificada (12-14V)
- [ ] Caixa de Faraday fechada
- [ ] RTC com horário correto
- [ ] SD Card com espaço livre

### Ambiente
- [ ] Iluminação baixa/confortável
- [ ] Sem ruídos perturbadores
- [ ] Temperatura agradável
- [ ] Dispositivos eletrônicos afastados
- [ ] Schumann 7.83Hz ativo (opcional)

### Operador
- [ ] Descansado e receptivo
- [ ] Sem pressão de tempo
- [ ] Intenção clara definida
- [ ] Registro de intenção com hash (se usar `gerar_prova.py`)

### Documentação
- [ ] Data e hora registrados
- [ ] Condições ambientais anotadas
- [ ] Estado emocional do operador documentado
- [ ] Número da série identificado

---

## Registro de Sessão

### Template de Registro

```
═══════════════════════════════════════════════════════════
                   REGISTRO DE SESSÃO T.R.I.
═══════════════════════════════════════════════════════════

📅 Data: ____/____/______
⏰ Início: ____:____
⏰ Término: ____:____

👤 OPERADOR
   Nome: _________________________________
   Estado emocional (1-10): ____
   Nível de concentração (1-10): ____
   Observações: __________________________

🏠 AMBIENTE
   Local: _______________________________
   Temperatura: ____°C
   Iluminação: [ ] Baixa  [ ] Média  [ ] Alta
   Ruído: [ ] Silêncio  [ ] Baixo  [ ] Médio
   Schumann: [ ] Ativo  [ ] Inativo
   Outras pessoas presentes: ____

📊 SÉRIES EXECUTADAS

| # | Tipo | Trials | Início | Fim   | Observações |
|---|------|--------|--------|-------|-------------|
| 1 | HI   |        |        |       |             |
| 2 | LO   |        |        |       |             |
| 3 | BL   |        |        |       |             |
| 4 | HI   |        |        |       |             |
| 5 | LO   |        |        |       |             |
| 6 | BL   |        |        |       |             |

📝 OBSERVAÇÕES DA SESSÃO
___________________________________________________________
___________________________________________________________

🔐 Hash de intenção (se aplicável): 
___________________________________________________________

═══════════════════════════════════════════════════════════
```

---

## Critérios de Sucesso

### Nível 1: Sessão Individual (Não espere significância!)

| Métrica | Valor | Significado |
|---------|-------|-------------|
| Dados coletados | ✓ | Sessão válida |
| Sem erros de hardware | ✓ | Equipamento funcional |
| Registro completo | ✓ | Documentação ok |

### Nível 2: Após 10+ Séries

| Métrica | Valor | Significado |
|---------|-------|-------------|
| HI > BL | — | Tendência correta |
| LO < BL | — | Tendência correta |
| |Z| > 1.0 | — | Sinal emergindo |

### Nível 3: Após 100+ Séries (Semanas)

| Métrica | Valor | Significado |
|---------|-------|-------------|
| |Z| > 1.96 | p < 0.05 | Estatisticamente significativo |
| HI-LO consistente | — | Efeito replicável |
| Múltiplos operadores | — | Não é artefato individual |

### Nível 4: Após 500+ Séries (Meses)

| Métrica | Valor | Significado |
|---------|-------|-------------|
| |Z| > 3.0 | p < 0.001 | Altamente significativo |
| Comparável ao PEAR | ~3.8 | Replicação bem-sucedida |

---

## Experimentos Propostos

### EXPERIMENTO 1: Validação Básica (V)

**Objetivo:** Provar que intenção direcionada produz desvios.

| Fase | Condição | Duração | Esperado |
|------|----------|---------|----------|
| A | Sala vazia (controle) | 24h | Linha plana |
| B | Operador com intenção HI | 1h | Desvio positivo |
| C | Operador com intenção LO | 1h | Desvio negativo |

**Validação:** Se B > A e C < A, há correlação V → I.

### EXPERIMENTO 2: Fator Ambiental (F)

**Objetivo:** Testar se o ambiente afeta o resultado.

| Fase | Ambiente | Esperado |
|------|----------|----------|
| A | "Resistente": Luzes fortes, ruído, Wi-Fi | Efeito menor |
| B | "Condutivo": Escuro, silêncio, Faraday, Schumann | Efeito maior |

**Validação:** Se B >> A com mesmo operador, F afeta I.

### EXPERIMENTO 3: Fadiga/Decaimento

**Objetivo:** Verificar se a capacidade de influência decai com o tempo.

| Fase | Duração | Esperado |
|------|---------|----------|
| 0-15 min | Início | Efeito máximo |
| 15-30 min | Meio | Efeito decaindo |
| 30-60 min | Final | Efeito mínimo |

**Validação:** Se efeito decai exponencialmente, há "custo energético".

### EXPERIMENTO 4: Bonded Pairs (Avançado)

**Objetivo:** Testar se pares emocionalmente conectados produzem efeitos maiores.

| Configuração | Esperado (baseado PEAR) |
|--------------|-------------------------|
| Indivíduo solo | Baseline |
| Dupla mesmo sexo | Efeito nulo ou menor |
| Dupla sexos opostos | Efeito maior |
| Casal (bonded) | Efeito **7× maior** |

**Validação:** Comparar effect sizes entre configurações.

### EXPERIMENTO 5: FieldREG (Avançado)

**Objetivo:** Detectar efeitos em grupos sem intenção explícita.

| Contexto | Esperado |
|----------|----------|
| Reunião administrativa | ~Baseline |
| Grupo de meditação | Desvio significativo |
| Ritual/cerimônia | Desvio máximo |

**Validação:** Comparar variância entre contextos.

---

## ⚠️ Expectativas Realistas

### O Que Este Experimento NÃO Fará

- ❌ Provar nada em uma sessão
- ❌ Produzir resultados "impressionantes" visualmente
- ❌ Convencer céticos com pouco dado
- ❌ Gerar efeitos grandes (são da ordem de 10⁻⁴)

### O Que Este Experimento PODE Fazer

- ✅ Acumular evidência estatística ao longo do tempo
- ✅ Replicar parcialmente os resultados do PEAR
- ✅ Documentar correlações para análise futura
- ✅ Fornecer dados para investigação científica séria

### Citação do PEAR

> "Although the absolute effect sizes are quite small, of the order of 10⁻⁴ bits deviation per bit processed, over the huge databases accumulated the composite effect exceeds 7σ."

---

## 📚 Referências

- [00 - PEAR 12-Year Review (CRÍTICO)](7%20-%20Referências%20Científicas/Artigos/00%20-%20PEAR%2012-Year%20Review%20(CRÍTICO).md)
- [05 - FieldREG Anomalies](7%20-%20Referências%20Científicas/Artigos/05%20-%20FieldREG%20Anomalies%20in%20Group%20Situations.md)
- [06 - The PEAR Proposition](7%20-%20Referências%20Científicas/Artigos/06%20-%20The%20PEAR%20Proposition.md)

---

*Protocolo T.R.I. v2.0 — 22 de janeiro de 2026*
