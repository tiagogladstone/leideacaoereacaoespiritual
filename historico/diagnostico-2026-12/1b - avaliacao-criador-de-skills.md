# 1b - Avaliação: o que deve virar skill neste projeto

> Ótica: criador-de-skills. Feito em 11/dez/2026 a partir de `00 - Mapa do Projeto.md` (seção 6) e da estrutura de `pensadores/`.
> Nenhum arquivo de skill ou agente foi criado. Tudo o que está proposto aqui vai para `.claude/skills/` e `.claude/agents/` **do projeto**, nada em `~/.claude/`.

---

## 1. Critério usado

Uma frente vira skill quando é **tarefa recorrente com passos fixos e saída de formato fixo**. Se for trabalho de julgamento contínuo (desenhar o pré-registro, revisar firmware, consolidar a teoria), é agente, e a skill no máximo o aciona. Se acontece uma vez só (higiene do repositório), é tarefa e não skill: uma skill custa contexto em toda mensagem enquanto estiver carregada.

Três regras de desenho valem para todas as skills abaixo, por causa das diretrizes do dono:

1. **O lead é CEO e não executa.** Skill inline roda no modelo do lead (Fable), que é reservado a ele. Por isso quase todas as skills propostas usam `context: fork` com o campo `agent` apontando para um agente do projeto e o campo `model` explícito. Pela doc, com `context: fork` o `model` do frontmatter vira o modelo por chamada do subagente (`04-skills/skills.md:440`), que é o mecanismo alinhado à política de modelos. A exceção é `atualizar-memoria`, que precisa do histórico da conversa (o subagente de `context: fork` não vê a conversa, `skills.md:842`).
2. **Fontes classificadas.** As pesquisas de `pensadores/` já usam `[primária conferida]`, `[via secundária]` e `[sem citação literal localizada]`, e terminam com "Pendências de verificação". Toda skill de pesquisa herda essa convenção como contrato de saída. É o que protege a tese central de virar coleção de citações atribuídas.
3. **Cegamento.** Skills que tocam dados experimentais nunca mostram Z parcial, ordem de condições nem intenção sorteada a quem opera a sessão. Isso é regra de desenho da skill, não do agente.

Dois pontos a testar ao criar a primeira skill com `context: fork`:
- A doc diz que `context: fork` não é fork da conversa (`skills.md:846`), então o `Agent(fork)` em `permissions.deny` não deveria bloqueá-la. Não está testado.
- Agente recém-criado só é relido no turno seguinte (teste de 29/set/2026, `~/.claude/rules/agentes.md`). Criar o agente e invocar a skill no mesmo turno falha.

---

## 2. Skills propostas, por prioridade

### P0: servem agora, sem hardware, e alimentam a tese central

| # | Skill | Gatilho | Passos | Fork / modelo | Agente que acompanha |
|---|---|---|---|---|---|
| 1 | **`pesquisar`** | "pesquise o pensador X", "o que a tradição Y diz sobre…", "adicione X à frente ciência". Argumento: `<pensador ou tema> [frente]` | 1. Ler o arquivo da frente em `_analise/pensadores/` para não duplicar. 2. Localizar obra primária (texto, edição, capítulo/página ou URL). 3. Ficha no formato das frentes: quem é, o que disse sobre as 4 perguntas do projeto, citações com etiqueta de fonte, relação com a T.R.I. 4. Linha na tabela pensador × pergunta. 5. Seção "Pendências de verificação". 6. Gravar como seção nova no arquivo da frente, ou como `pesquisa-<tema>.md` quando for tema (modelo Nostradamus/Chico/TCI) | fork · `sonnet` | `pesquisador-de-pensadores` (novo). Escopo: religião, espiritualidade, ciência e pontes/céticos. Não cobre estatística nem hardware |
| 2 | **`verificar-fontes`** | Depois de toda execução de `pesquisar`; "confira as citações de X"; antes de citar algo em doc público. Argumento: caminho do `.md` | 1. Extrair cada citação literal e cada número. 2. Conferir contra o TXT/PDF local (mapa TXT→MD da seção 2.4 do Mapa) ou a URL citada. 3. Rotular: conferida, divergente (com o valor certo), sem fonte. 4. Anexar ou atualizar a seção "Verificação". 5. Não reescrever o texto: só reportar e marcar | fork · `sonnet` | `auditor-de-fontes` (novo). Cobre também a frente 8 (artigos de `docs/7`) |
| 3 | **`controle-de-qualidade`** | Antes de commitar ou publicar qualquer coisa em `docs/`, `README.md` ou e-mail; antes de aceitar qualquer resultado de dado; "isso é sinal ou é artefato?". Argumento: caminho | Pergunta única: o sinal é real ou é artefato/erro? 1. Checklist de engenharia: artefato físico (bobina no trilho do ADC, batimento DAC × amostragem, Wi-Fi, blindagem), bug de software, viés do bit, comparações múltiplas, *optional stopping*, parâmetro divergente entre docs. 2. Afirmação maior que o dado ("provado", "validado", "à prova de fraude"), número sem fonte, critério de sucesso ou fracasso ausente. A seção B8 de `pensadores/pontes-e-ceticos.md` entra só como lista de modos de falha conhecidos. 3. Para cada achado: trecho, modo de falha, como testar ou corrigir. 4. Veredito: aprovado / aprovado com ajustes / reprovado | fork · `opus` (QA adversarial) | `auditor-de-sinal` (novo; frente 10). Reporta e para, não edita |
| 4 | **`atualizar-memoria`** | Fim de etapa, decisão tomada, mudança de próximo passo, antes de `/compact` | 1. Listar decisões e pendências da sessão. 2. Gravar em `memory/decisoes.md`, `pendentes.md`, `sessoes.md` do projeto. 3. Sincronizar o `project_*.md` do auto-memory. 4. Comparar datas dos dois e avisar se ficou algo para trás | **inline** (precisa do histórico) · sem `model` | Nenhum. Depende da frente 1 ter criado `memory/` |

### P1: método e a síntese da tese

| # | Skill | Gatilho | Passos | Fork / modelo | Agente |
|---|---|---|---|---|---|
| 5 | **`leitura-critica`** | Artigo novo (PDF, TXT ou DOI) entra na biblioteca. Argumento: caminho ou DOI | Template fixo: desenho, n, efeito, p, pré-registro sim/não, controles, limitações, replicações independentes (com resultado), o que muda para o projeto. Marca "fonte lida" ou "resumo sem fonte". Grava em `docs/7` ou `_analise/` | fork · `sonnet` | `auditor-de-fontes` (mesmo da 2) |
| 6 | **`mapa-intersecao`** (**absorvida pelo `curador-da-tese` do time de saberes; ver `1c - desenho-time-saberes.md`**) | "Onde religião, espiritualidade e ciência convergem sobre a pergunta N?"; depois de cada lote de `pesquisar` | 1. Ler as 4 frentes de `pensadores/`. 2. Para cada uma das 4 perguntas do projeto: o que cada tradição afirma, onde converge, onde diverge, o que é testável e o que é metafísico. 3. Só usa citação já marcada como conferida; o resto vai como paráfrase. 4. Atualizar um arquivo único de síntese | fork · `opus` (síntese) | `curador-da-tese` (novo; decidido em 11/dez/2026: agente separado do pesquisador) |
| 7 | **`selar-documento`** | Antes de publicar o pré-registro, o plano de análise ou a intenção de uma sessão. Argumento: caminho | 1. Gerar nonce aleatório. 2. SHA-256 de (conteúdo + nonce). 3. Carimbo OpenTimestamps, se o cliente estiver instalado (conferir; não instalar de fonte não verificada). 4. Registrar hash, data e caminho num log versionado; nonce guardado fora do repositório até a revelação. Corrige as falhas do `gerar_prova.py` (sem nonce, cobre só a intenção) | fork · `haiku` + `effort: low` (mecânico) | Nenhum; script no diretório da skill |
| 8 | **`validar-analisador`** | Toda mudança em `docs/6 - Projeto Tecnico/scripts/` | 1. Gerar dados sintéticos nulos: Z deve ficar perto de 0 por condição. 2. Injetar efeito conhecido: deve ser recuperado. 3. Viés de bit conhecido: o desviesamento deve removê-lo. 4. Reportar passa/falha. É a rede que teria pego o bug do `index // 200` | fork · `sonnet` | `analista-reg` (novo, frente 4) |
| 9 | **`sincronizar-parametros`** | Antes de commit que toque `docs/4`, `5`, `6`, `8`, `9`, README ou e-mails | Conferir cada parâmetro (taxa, custo, nº de artigos, comandos, efeito, datas) contra um arquivo-fonte único (a criar na frente 11) e listar divergências com arquivo e linha. Não corrige sozinho | fork · `haiku` + `effort: low` | Nenhum |

### P2: só depois de hardware montado e pré-registro publicado

| # | Skill | Gatilho | Passos | Fork / modelo | Agente |
|---|---|---|---|---|---|
| 10 | **`registrar-sessao`** | Só por `/registrar-sessao` (`disable-model-invocation: true`): o operador inicia | 1. Sortear a ordem HI/LO/BL e a condição da bobina, sem exibir. 2. Selar intenção + plano via `selar-documento`. 3. Abrir a ficha da sessão (operador, estado declarado antes, ambiente classificado antes, hora, hash). 4. Registrar em `data/sessoes/`. Nada de Z ao vivo | inline com script (precisa do operador) | `analista-reg` |
| 11 | **`analisar-lote`** | Só nos marcos do pré-registro | 1. Conferir hash dos arquivos brutos. 2. Rodar o analisador validado (exige a 8 verde). 3. Calcular só o desfecho primário pré-registrado; exploratório em seção separada e rotulado. 4. Recusar análise fora do calendário (evita *optional stopping*) | fork · `sonnet` para rodar, leitura final pelo `auditor-de-sinal` | `analista-reg` |

---

## 3. O que não vira skill

| Frente do Mapa | Por quê | Forma |
|---|---|---|
| 1. Higiene do repositório | Acontece uma vez. A `init-projeto` da biblioteca global está marcada como não usada pelo dono | Tarefa direta. Pré-requisito da `atualizar-memoria` e de criar `.claude/` no projeto |
| 2. Desenho estatístico e pré-registro | Julgamento contínuo | Agente (opus). Usa `selar-documento` no fim |
| 3 e 5. Firmware e eletrônica | Trabalho técnico de engenharia, não fluxo repetível | Agentes técnicos |
| 6 e 7. Teoria e proveniência | Redação autoral com o dono | Agentes; passam pelo `controle-de-qualidade` antes de publicar |
| 12. Divulgação | Bloqueada até haver dados de calibração | Agente, mais tarde |
| 13. Privacidade e direitos | Decisão do dono, operação possivelmente destrutiva no histórico | Dentro da frente 1, com autorização |
| 14. Pesquisa histórica | Mesmo fluxo da 1 | Coberta por `pesquisar` |

---

## 4. Agentes novos que acompanham as skills

| Agente | Usado por | Observação |
|---|---|---|
| `pesquisador-de-pensadores` | `pesquisar` (e talvez `mapa-intersecao`) | Escopo negativo explícito: não interpreta como prova, não atribui citação sem fonte |
| `auditor-de-fontes` | `verificar-fontes`, `leitura-critica` | Reporta e marca; não reescreve |
| `auditor-de-sinal` | `controle-de-qualidade`, leitura final da `analisar-lote` | Controle de qualidade de engenharia: separa sinal de artefato e erro. Não é advogado do ceticismo |
| `analista-reg` | `validar-analisador`, `registrar-sessao`, `analisar-lote` | Herda a frente 4 |
| `curador-da-tese` | `mapa-intersecao` | Síntese da interseção religião × espiritualidade × ciência. Coleta fica com o `pesquisador-de-pensadores` |

Todos com `model: inherit` ou sem campo `model` no frontmatter: quem define o modelo é a skill (`model` com `context: fork`) ou a chamada de spawn. Cada par skill+agente depende um do outro e será entregue junto.

---

## 5. Ordem de criação recomendada

1. Frente 1 (criar `.claude/`, `memory/`, `CLAUDE.md` do projeto). Sem isso, as skills não têm onde morar nem onde gravar.
2. `pesquisar` + `pesquisador-de-pensadores` e `verificar-fontes` + `auditor-de-fontes`. Testar a dupla num pensador já pesquisado, para comparar com o que está em `pensadores/`.
3. `controle-de-qualidade` + `auditor-de-sinal`, rodando primeiro sobre o `README.md` como teste.
4. `atualizar-memoria`.
5. P1 conforme as frentes 2, 4 e 11 andarem. P2 só depois do hardware.

Decisões tomadas em 11/dez/2026 (delegadas ao lead): (a) dois agentes, `pesquisador-de-pensadores` (coleta) e `curador-da-tese` (síntese); (b) `_analise/` entra no git, então `pesquisar` grava em `_analise/`; (c) o revisor tem foco de engenharia, não de ceticismo: `controle-de-qualidade` + `auditor-de-sinal`.
