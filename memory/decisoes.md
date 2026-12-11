# Decisões

> Registro datado, com a mais recente no topo. Cada decisão diz o que foi decidido e por quê.
> Toda decisão nova registrada aqui também precisa ir para o auto-memory do Claude Code (ver `CLAUDE.md`, seção Memória).

## 11/dez/2026: agentes da primeira onda

- **Criados em `.claude/agents/`:** `metodologo-reg`, `engenheiro-pipeline`, `analista-reg` e `auditor-de-sinal` (T-019 a T-022). Sem `model` no arquivo: o modelo vem no spawn (opus para o metodólogo e o auditor, sonnet para os outros dois). Os três agentes que escrevem (metodólogo, engenheiro e analista) usam `memory: local`, fora do git. O `auditor-de-sinal` não tem memória e tem `disallowedTools: Write, Edit`. Casos de teste em `_analise/agentes-casos-de-teste.md`.
- **Regra: agente que só lê não leva `memory:`.** Com a memória ligada e a escrita bloqueada, o agente tenta gravar a memória e recebe erro. Isso aconteceu nos casos S2, S3 e S5 dos testes (`_analise/testes-agentes-resultado.md`) e foi corrigido no commit `85c56f5`.
- **Fonte única de parâmetros do Porteiro:** `config/parametros-porteiro.json`. É JSON porque o Python lê sem dependência extra. O dono do arquivo é o `metodologo-reg`; o daemon e o analisador leem dele e não trazem número de protocolo solto no código (T-054).

## 11/dez/2026: organização do repositório

- **O repositório no GitHub é público.** Por isso saíram do índice do git, sem sair do disco: `.DS_Store`, `docs/email_contacts.md` (privacidade de terceiros) e todos os PDFs e TXTs de texto integral de `docs/7` (direito autoral, inclusive o livro *Margins of Reality*). A lista completa está em `_analise/movimentacoes.md`.
- **O histórico antigo não foi limpo.** Os arquivos acima continuam nos commits anteriores. Limpar o histórico é decisão do dono, ainda pendente.
- **`_analise/` entra no git.** Os textos de Nostradamus saíram dela: Garencières (domínio público) está em `fontes/esoterismo/pd/nostradamus/` e Le Pelletier, em `fontes/esoterismo/local/nostradamus/`, fora do git por CC BY-SA.
- **Fluxo de git:** o trabalho vai para a branch `reestruturacao`, nunca direto na `main`. Os commits são granulares, com mensagens claras em português. O dono revisa no GitHub e faz o merge.
- **Revisão humana enxuta; o git é o histórico.** Docs podem ser editados ou recriados direto. Arquivos podem ser movidos, desde que a lista seja registrada antes em `_analise/movimentacoes.md`.
- **Proteções do projeto** (`.claude/settings.json`):
  - leitura de `.env` negada;
  - edição de `_privado/` e dos PDFs e TXTs de `docs/7` negada;
  - confirmação antes de `git push`, `git rm` e `git filter-repo`;
  - hook H1 barra commit com arquivo privado e `git add -f`;
  - hook H2 barra push para a `main`;
  - hook H3 injeta `memory/pendentes.md` no início de cada sessão.
- **Agentes e skills** só na etapa 3, depois do backlog. **LICENSE** só depois da decisão do dono.

## 10/dez/2026: método de trabalho e tese

- **Tese central:** religião, espiritualidade e ciência têm uma interseção, e é nela que se busca a verdade. Toda análise olha pelas três frentes e seus maiores pensadores, procurando convergência. Base em `_analise/pensadores/`.
- **Foco em construir:** o objetivo é descobrir como fazer o aparelho e o experimento funcionarem. Controles, calibração e pré-registro são ferramentas de engenharia para saber o que funciona e iterar (por exemplo, o viés do limiar 2048 fabrica sinal falso). Não são uma defesa contra críticos. Os resultados são relatados com honestidade, inclusive os nulos.
- **O lead é o CEO do projeto:** ele decide, quebra o trabalho, faz os briefs, consolida e reporta. A execução vai para agentes, teammates e workflows.
- **Plano em etapas:**
  1. análise completa do projeto e pesquisas (Nostradamus, Chico Xavier, TCI);
  2. avaliação do mapa pelos especialistas;
  3. organização nos padrões;
  4. agentes por frente no projeto;
  5. sincronização com o GitHub.
- **Pesquisa histórica com rótulos:** cada afirmação é marcada como documentada, relatada ou apenas atribuída, e toda aproximação com o projeto leva a marca [INTERPRETAÇÃO].

## dez/2025 a jan/2026: decisões técnicas herdadas (docs 8 e 9)

Registradas aqui para ter uma fonte única. A origem está em `docs/8` e `docs/9`.

- Amostragem de **1000 Hz** e **trials de 200 bits**, como no PEAR.
- Protocolo **tripolar HI/LO/BL**.
- **RTC DS3231 + cartão SD** no firmware v2.0, para coleta contínua com carimbo de tempo.
- Relação central revista para **`I = V × U × F`**, com U como fator inconsciente (doc 8). Ainda sem unidade nem medida independente.
- **"Proof of Intent":** a intenção é registrada antes da sessão com hash SHA-256 e OpenTimestamps (doc 2.1, `gerar_prova.py`).
