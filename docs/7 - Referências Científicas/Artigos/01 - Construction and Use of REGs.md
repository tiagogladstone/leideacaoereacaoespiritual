# 📄 Construction and Use of Random Event Generators in Human/Machine Anomalies Experiments

## Dados do Artigo

| Campo | Informação |
|-------|------------|
| **Título Original** | Construction and Use of Random Event Generators in Human/Machine Anomalies Experiments |
| **Fonte** | PEAR Technical Note 98002 |
| **Ano** | 1998 |
| **Páginas** | 10 |
| **Autor** | PEAR Laboratory |
| **Link** | https://icrl.org/papers/construction-and-use-of-random-event-generators-in-human-machine-anomalies-experiments |

---

## ⭐ Relevância para o Projeto

**NÍVEL: ⭐⭐⭐ FUNDAMENTAL**

Este é provavelmente o artigo **mais importante** para o nosso projeto porque ensina:
- Como construir um REG (Random Event Generator)
- Como usar corretamente em experimentos
- Especificações técnicas do equipamento

---

## � Conteúdo Principal

### Fontes de Ruído Utilizadas pelo PEAR
1. **Ruído térmico** (Johnson noise) em resistores
2. **Ruído shot** em junções semicondutoras
3. **Avalanche noise** em diodos Zener ou transistores reversos
4. **Decaimento radioativo** (mais cara, mais "pura")

### Especificações do REG PEAR
| Parâmetro | Valor |
|-----------|-------|
| **Fonte de ruído** | Elgenco #3602A-15124 (junção semicondutora) |
| **Taxa de amostragem** | 1000 bits/segundo |
| **Trials** | 200 bits cada |
| **Média esperada** | 100 |
| **Desvio padrão** | 7.07 |
| **Modo de contagem** | XOR alternado para eliminar bias |

### Circuito Básico
```
[Fonte de Ruído] → [Amplificador] → [Comparador] → [Contador] → [Computador]
```

---

## 🔗 Conexão com Nosso Projeto

| Aspecto | PEAR | T.R.I. |
|---------|------|--------|
| **Fonte de ruído** | Elgenco (junção) | BC547 avalanche reverso |
| **Amplificador** | Op-Amp dedicado | MCP6002 Rail-to-Rail |
| **Saída** | Bits 0/1 | ADC 12-bit → bit via threshold |
| **Taxa** | 1000 Hz | 1000 Hz ✅ |
| **Trials** | 200 bits | 200 bits ✅ |

### O que Implementamos do Artigo:
- ✅ Fonte de ruído por avalanche
- ✅ Amplificação com Op-Amp
- ✅ Taxa de 1000 Hz
- ✅ Trials de 200 bits
- ✅ Calibração prévia
- ✅ Testes de aleatoriedade

---

## 📥 Como Acessar

1. Acesse https://icrl.org/papers/
2. Faça cadastro gratuito em https://icrl.org/joining-icrl
3. Faça login e baixe o PDF

---

## 📝 Notas Técnicas para Replicação

### Por que BC547 em vez de diodo Zener?
O BC547 em modo avalanche reverso (~12V na junção B-E) produz ruído com:
- Amplo espectro de frequência
- Aleatoriedade quântica verdadeira
- Custo baixo (~R$0,50)
- Fácil de obter

### Cuidados de Montagem
1. Tensão de polarização reversa precisa ser >10V
2. Amplificação suficiente para atingir swing completo do ADC
3. Blindagem contra EMI (gaiola de Faraday)
4. Ground virtual no ponto médio (1.65V)

---

*Referência atualizada em 22 de janeiro de 2026*

*Referência catalogada em 7 de dezembro de 2025*
