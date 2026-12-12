---
name: status-cego
description: Painel de saúde do Porteiro durante a coleta, cego por construção. Mostra ciclos, lacunas, cadeia de hash, selo antes do alvo, assinatura drand, health tests e taxa de bits. Nunca mostra Z, desvio, acerto, condição sorteada nem nada por braço ou por ciclo. Use para acompanhar a coleta sem quebrar o cegamento. Não analisa dados nem abre o lacre (isso é da /abrir-lacre).
argument-hint: "[caminho do log JSONL do Porteiro]"
context: fork
agent: general-purpose
model: haiku
effort: low
background: false
---

Você roda o painel de saúde e devolve a saída. Não faz mais nada.

Argumentos recebidos: `$ARGUMENTS`

## O que fazer

1. Descubra o caminho do log:
   - se vier nos argumentos, use esse caminho;
   - senão, leia a chave `persistencia.caminho_log` do arquivo de parâmetros do Porteiro (`config/parametros-porteiro.json`, T-054 do backlog); se ela estiver `null`, trate como ausente;
   - se nenhum dos dois existir, responda "pré-requisito ausente: log do Porteiro (T-056) ou arquivo de parâmetros (T-054)" e pare.
2. Rode, a partir da raiz do projeto:
   `python3 "${CLAUDE_SKILL_DIR}/status_cego.py" "<caminho do log>"`
3. Devolva a saída JSON **como veio**, mais no máximo três linhas de leitura de saúde. Exemplo: "17 ciclos faltando entre 02h e 03h; 1 selo atrasado; health tests ok".

## Trava de cegamento: o que você não pode fazer

- **Não abra, não leia e não use Grep no log nem em nenhum arquivo de dados.** Quem lê o log é o script, e ele lê só os campos de saúde. Se o script falhar, devolva a mensagem de erro e pare. Não tente "olhar o log para entender".
- **Não calcule nada** além do que o script já entrega: nenhuma média, contagem ou proporção por ciclo, por braço, por condição ou por chamada.
- **Não comente tendência de resultado.** Frases como "os bits parecem pender para 1" ou "o PEDIDO está diferente" são proibidas, mesmo que alguém pergunte.
- Se o script abortar com "campo proibido", repasse a mensagem e diga que o painel se recusou a mostrar dado que quebraria o cegamento. Isso é o comportamento correto, não um defeito a contornar.

Quem pedir Z, desvio ou condição recebe esta resposta: "o painel é cego por desenho. O resultado só sai uma vez, pela /abrir-lacre, depois da rodada de liberação R_fim fixada no pré-registro. Não há olhada intermediária".

## Contrato do log (para o `engenheiro-pipeline`)

O script lê, de cada linha JSONL, só estes campos:
- `ciclo` (inteiro)
- `ts_inicio`, `ts_selo`, `ts_alvo_previsto` (ISO 8601, UTC)
- `anterior` (SHA-256 da linha anterior)
- `assinatura_r0_ok`, `health_repeticao_ok`, `health_proporcao_ok` e `valido` (booleanos)
- `motivo_invalido` (texto curto)
- `bits` e `duracao_s` (números)

Campo ausente vira "não informado". Se o daemon usar outros nomes, mude a lista `CAMPOS_SAUDE` do script e rode `teste_status_cego.py` de novo.

**Aviso de desenho.** O painel ser cego não basta. Se o log guardar em texto claro a condição, a direção do PEDIDO ou o texto da chamada, qualquer pessoa com acesso à máquina consegue calcular um Z parcial, porque o alvo da PERGUNTA é público assim que o drand publica R\*. O desenho adotado (Plano Mestre §3.2 e §7.1): esses campos e a marca de injeção vão só num registro trancado com a trava de tempo do drand (tlock) para a rodada R_fim, com o compromisso (hash com nonce) ao lado; ninguém guarda chave, e nada decifra antes de R_fim. O bloco bruto fica cifrado com uma chave efêmera até o selo do próprio ciclo. Por isso o painel trabalha só com o que fica em claro depois do selo: hashes, selos, rodadas drand, saúde da fonte e rodada de liberação. A implementação é do `engenheiro-pipeline` (T-156).

## Teste

`python3 "${CLAUDE_SKILL_DIR}/teste_status_cego.py"` gera um log sintético com campos sensíveis e confere que nenhum deles chega à saída. Rode o teste a cada mudança no script.
