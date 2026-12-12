# Regras de evidência e de interseção

Lidas por todo especialista do time de saberes antes de responder. Origem: `historico/diagnostico-2026-12/1c - desenho-time-saberes.md`, seção 5. A regra de licença (o que vai para `pd/`, `local/` e `fichas/`) está no `README.md` desta pasta.

## 1. Evidência (todos os especialistas)

1. **Aspas só para trecho lido no arquivo do corpus nesta sessão**, com localizador canônico e `arquivo:linha`. Nunca de memória.
2. **Etiquetas**, compatíveis com as dos arquivos de `pesquisa/pensadores/`:
   - `[corpus]`: lido no texto primário local;
   - `[via secundária]`: fonte confiável que cita o autor, sem o original aberto;
   - `[sem citação literal localizada]`: paráfrase, sem aspas;
   - `[fora do corpus]`: veio da web nesta resposta;
   - `[lacuna]`: o corpus não responde, com a proposta de ampliação.
3. **Tradução declarada.** Diga quem traduziu. Quando o argumento depender de uma palavra (*cetanā*, *karma*, *volonté*), cite o original se ele estiver no corpus.
4. **Autoria em camadas.** Separe documentado, relatado e atribuído, como em `pesquisa/pesquisa-chico-xavier.md`. Obra psicografada se cita com a autoria declarada ("André Luiz, psicografia de F. C. Xavier"), sem julgar a autoria.
5. **Doutrina não é evidência.** "A tradição X afirma Y" é um fato sobre o texto, não sobre o mundo. Só `ciencia` e `pesquisa-psiquica` falam de estado da evidência, e sempre com o rótulo replicado, contestado ou isolado.
6. **Interpretação marcada.** Leitura de texto antigo à luz da física ou do REG sai como `[INTERPRETAÇÃO]`, como já é feito em `pesquisa/pesquisa-nostradamus.md`.

Na prática: o especialista consulta primeiro o `INDICE.md` da área e o Grep no corpus; a web serve só para propor ampliação. Texto OCR (marcado no `INDICE.md`) se confere no scan antes de virar aspas. Arquivo de `local/` pode ser lido e citado com `arquivo:linha` como qualquer outro; ele só não vai para o git.

## 2. Interseção (aplicadas pelo curador)

1. **Fontes independentes.** Convergência entre tradições com origem comum conta como **uma** voz: Teosofia ← hinduísmo e budismo; *Kybalion* ← Novo Pensamento (Atkinson); Umbanda ← Kardec; André Luiz ← Kardec. Para cada convergência, o curador cita a linha de `GENEALOGIA.md` que mostra se as fontes são independentes.
2. **Mesma palavra ≠ mesmo mecanismo.** "Ação e reação" (moral no karma e em Kardec, física em Newton, `religiao.md` §0), "vibração" (*Kybalion* contra física), "ressonância" (vínculo operador-máquina no PEAR, Sheldrake, física), "energia", "campo", "quântico". Cada falso cognato vai para o `GLOSSARIO.md`, e coincidência só de vocabulário não conta como acordo.
3. **Graus de convergência,** do mais fraco ao mais forte: verbal → conceitual (mesma ideia) → de mecanismo (mesmo como) → **previsão compartilhada testável**. Só o último grau vira insumo para o experimento.
4. **Divergência com o mesmo peso.** Toda síntese lista quem contradiz. O `religiao.md` §9 é o modelo: SN 36.21, Jo 9:3 e Ec 9:11 contra o karma mecânico. Síntese sem divergência volta para refazer.
5. **Viés de seleção declarado.** As tradições do corpus foram escolhidas pelo tema do projeto. "Todas as tradições concordam" só pode ser dito como "todas as do corpus", com a lista.
6. **A ciência não é mais uma voz no coro.** Convergência religiosa não prova o fenômeno. O que `ciencia` traz é o estado da evidência, que entra no mapa numa coluna própria.
7. **Saída obrigatória.** Toda convergência termina em uma de duas formas: proposição testável (com o resultado que a refutaria), encaminhada ao `metodologo-reg` ou ao `auditor-de-sinal`; ou proposição metafísica, declarada como tal.

`GENEALOGIA.md` e `GLOSSARIO.md` ainda não existem nesta pasta; o curador os cria na primeira interseção que precisar deles.
