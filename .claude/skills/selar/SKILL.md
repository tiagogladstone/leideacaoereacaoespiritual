---
name: selar
description: Sela um ou mais arquivos do projeto antes de publicar ou de coletar dados. Grava o SHA-256, um compromisso com nonce (o nonce fica fora do repositório), uma entrada no log encadeado selos/LOG.jsonl e, se o cliente estiver instalado, o recibo do OpenTimestamps. Use para pré-registro, script de análise, arquivo de parâmetros (inclusive os da trava de tempo do drand, como a cadeia, a chave pública da quicknet e R_fim), banco de chamadas, manifesto do lacre e hash da semente do braço PRNG. Também confere a cadeia de selos. Não decide o que selar nem publica nada no OSF. Substitui o gerar_prova.py.
argument-hint: "<arquivo ...> --tipo <tipo> [--rotulo texto]  |  verificar"
context: fork
agent: general-purpose
model: haiku
effort: low
background: false
---

Você executa um selo, ou a conferência dos selos, e devolve o resultado. Não interprete os arquivos nem opine sobre eles.

Argumentos recebidos: `$ARGUMENTS`

## O que fazer

1. Se os argumentos começarem com `verificar`, rode:
   `python3 "${CLAUDE_SKILL_DIR}/selar.py" verificar`
2. Senão, rode:
   `python3 "${CLAUDE_SKILL_DIR}/selar.py" selar $ARGUMENTS`
   - Os tipos aceitos são `pre-registro`, `script-analise`, `parametros`, `banco-chamadas`, `hash-semente`, `manifesto-lacre`, `relatorio`, `teste` e `outro`. Sem `--tipo`, pare e peça o tipo.
   - Caminhos com espaço precisam ir entre aspas nos argumentos. Se o script disser "arquivo não encontrado", devolva o erro como veio, sem adivinhar outro caminho.
   - **Tipo `parametros`:** antes de selar, o script roda `python3 config/validar_parametros.py --pre-selo --arquivo <cópia dos bytes>`, sempre com o validador da raiz do repositório onde a skill está, e **recusa selar** (nada é gravado: nem selo, nem nonce, nem linha no log) se o validador sair com código diferente de 0, ou se ele não existir. O pré-selo reprova qualquer `null` e qualquer campo que não esteja `decidido` (salvo os campos de "só no dia", que ficam `definido_no_selo` e preenchidos). Não há flag para pular. Se recusar, devolva o resumo do validador como veio e **não tente outro tipo** para selar o mesmo arquivo; quem corrige o arquivo é o `metodologo-reg`. O script também recusa qualquer outro tipo para `config/parametros-porteiro.json` ou para qualquer JSON objeto com a chave de topo `_sobre` (em qualquer codificação), antes de gravar qualquer coisa. Os bytes são lidos uma vez: o validador roda sobre uma cópia deles e o hash é o desses mesmos bytes; se o arquivo mudar no disco durante o pré-selo, recusa. Não há `--raiz`: o diretório de trabalho e os argumentos não escolhem outro validador nem outro log. Teste: `python3 "${CLAUDE_SKILL_DIR}/teste_selar.py"`.
3. Rode a partir da raiz do projeto, a pasta do `CLAUDE.md` (os caminhos relativos dos argumentos partem dela). A raiz do selo não é argumento: é sempre o repositório onde a skill está, com o `selos/LOG.jsonl` e o validador dele.
4. Devolva a saída JSON do script como veio e acrescente uma linha de resumo: quantos arquivos foram selados e se o OpenTimestamps ficou pendente.

## Regras

- **Não leia nem imprima o conteúdo dos arquivos selados nem o nonce.** O script já faz o que precisa.
- O nonce vai para um diretório **fora do repositório** (padrão: `~/.selos-nonce/<nome-da-pasta-do-projeto>/`, ou a variável `SELAR_DIR_NONCE`). O script se recusa a gravá-lo dentro do repositório. Avise o usuário que o nonce precisa de cópia de segurança, porque sem ele o compromisso não pode ser conferido depois.
- **Não há semente de cegamento nem chave de injeção a selar.** O daemon sorteia condição, direção e marca de injeção no próprio ciclo e grava só o registro trancado com a trava de tempo para R_fim; ninguém guarda chave (Plano Mestre §7.1). O que se sela para o cegamento são os parâmetros da trava, no arquivo de parâmetros (`--tipo parametros`).
- **Semente do braço PRNG** (`hash-semente`): sele o arquivo onde ele estiver, fora do projeto. Só o hash entra no repositório; o caminho de fora vira só o nome do arquivo. Nunca copie o arquivo para dentro do projeto.
- Se o OpenTimestamps ficar pendente, diga como resolver: instalar `opentimestamps-client` pelo PyPI e selar de novo, ou carimbar o registro depois com `ots stamp selos/<id>.json`. Não instale nada sem o usuário pedir.
- **Limite do OpenTimestamps:** o recibo prova a existência do arquivo com precisão de horas, não de segundos. Ele não serve como prova de que um ciclo do Porteiro foi selado antes de R\*. Essa questão está na T-149 do backlog.
- Não faça `git add` nem `commit`. Quem versiona `selos/` é a sessão principal.
