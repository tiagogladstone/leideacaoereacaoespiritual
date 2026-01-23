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
| **Link** | https://icrl.org/papers/random-event-generator-qualification-calibration-and-analysis |

---

## ⭐ Relevância para o Projeto

**NÍVEL: ⭐⭐⭐ FUNDAMENTAL**

Este artigo é **essencial** para garantir que nosso equipamento funciona corretamente:
- Como validar que o REG é realmente aleatório
- Como calibrar o equipamento
- Como analisar os dados corretamente

---

## 📋 Resumo do Conteúdo

### Objetivo Principal
Estabelecer procedimentos rigorosos de qualificação e calibração para garantir que os geradores de eventos aleatórios (REGs) estejam livres de irregularidades, vieses ou artefatos antes de serem usados em experimentos de interação homem-máquina.

### Metodologia
- Testes de qualificação inicial para verificar especificações de design
- Testes de sensibilidade ambiental (temperatura, campos eletromagnéticos)
- Calibrações contínuas com amostras do mesmo tamanho dos experimentos
- Bateria de testes estatísticos: análise de séries temporais, goodness-of-fit, espectro de Fourier, comparações arcsine
- **Protocolo tripolar (HI/LO/BL)**

### Principais Descobertas
- Os REGs produzem distribuições normais com parâmetros indistinguíveis das predições teóricas gaussianas
- Nenhuma evidência de não-aleatoriedade em qualquer nível de concatenação dos dados de calibração
- Os failsafes mecânicos e elétricos protegem a integridade da operação

### Conclusão
Os procedimentos de qualificação e calibração garantem que os REGs funcionam de acordo com as especificações, permitindo a demonstração e avaliação de anomalias estatísticas em dados experimentais.

---

## 📊 Dados Técnicos (Aplicáveis ao T.R.I.)

| Parâmetro | Valor PEAR | Aplicação T.R.I. |
|-----------|------------|------------------|
| **Taxa de amostragem** | 1000 bits/segundo | ✅ Implementado |
| **Tamanho dos trials** | 200 binários por trial | ✅ Implementado |
| **Tamanho das runs** | 50, 100 ou 1000 trials | Usar 1000 |
| **Protocolo** | Tripolar (HI/LO/BL) | ✅ Implementado |
| **Fonte de ruído** | Elgenco #3602A-15124 (junção semicondutora) | BC547 avalanche |
| **Modo de contagem** | Alternado (+/-) para eliminar drift | Implementar |
| **Média teórica** | µ = 100 (para n=200, p=0.5) | ✅ |
| **Desvio padrão teórico** | σ = √50 ≈ 7.07 | ✅ |
| **Calibrações realizadas** | 50+ runs de 1000 trials cada | Replicar |

---

## 💬 Citações Importantes

> "Statistical anomalies in the interaction of human operators with microelectronic random event generators (REGs) can be credibly established only after the equipment, protocols, and analytical methods have been demonstrated to be free of any consequential irregularities, biases, or artifacts."

> "The experimental protocols are invariably 'tripolar' in format: data are generated in runs of 50, 100, or 1000 trials under three interspersed, prerecorded directional intentions with all other conditions held constant."

> "This design provides the ultimate control against physical artifact, since any such spurious influence would have to correlate with the operator's prestated intentions in order to produce any systematic bias in the output data."

---

## 🔗 Conexão com Nosso Projeto

| Fase | Aplicação |
|------|-----------|
| **Antes de usar** | Qualificar o TRNG — verificar se é realmente aleatório |
| **Setup** | Calibrar usando os trimpots |
| **Experimentos** | Analisar dados usando métodos validados |
| **Troubleshooting** | Identificar se problemas são do equipamento ou do fenômeno |

### Implementado no T.R.I.:
- ✅ Script `validar_aleatoriedade.py` baseado nos testes deste artigo
- ✅ Taxa de 1000Hz no firmware
- ✅ Protocolo tripolar (HI/LO/BL/CAL/SV)
- ✅ Trials de 200 bits

---

## 📥 Como Acessar

1. Acesse https://icrl.org/papers/
2. Faça cadastro gratuito
3. Baixe o PDF
4. **Também disponível em:** [txts/03 - REG Qualification Calibration Analysis.txt](txts/03%20-%20REG%20Qualification%20Calibration%20Analysis.txt)

---

## 📝 Minhas Anotações

### Testes de Qualificação a Fazer
- [ ] 
- [ ] 
- [ ] 

### Procedimento de Calibração
1. 
2. 
3. 

### Métodos de Análise
- 
- 

---

*Referência catalogada em 7 de dezembro de 2025*
