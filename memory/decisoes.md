# Decisões

> Registro datado, com a mais recente no topo. Cada decisão diz o que foi decidido e por quê.
> Toda decisão nova registrada aqui também precisa ir para o auto-memory do Claude Code (ver `CLAUDE.md`, seção Memória).

## 12/dez/2026 (noite): S1, primeiras decisões e revisão do desenho pela T.R.I.

- **T-034 e T-035, aprovadas pelo dono.** O Plano Mestre e o backlog são a base do trabalho. O nulo se publica, e "a contraparte não quis" não explica um nulo depois do fato.
- **T-042, aprovada pelo dono:** o cegamento é pela trava de tempo do drand (tlock), sem guardião de chave. Confirma o desenho de 11/dez.
- **Não repetir o caminho do PEAR (dono).** A F1, como está no PM (sala vazia, sem humano, 1 ciclo por minuto, 24 h por dia, nada sintonizado), testa a versão "a vontade basta". Pela própria T.R.I., essa versão não deveria funcionar:
  - em `I = V × F`, o F é alto com médium e ambiente preparado (`docs/1-teoria/teoria-da-ressonancia-intencional.md:27-34`);
  - a teoria diz que "a fonte se cansa" (`docs/1-teoria/lei-de-acao-e-reacao.md:22-25`).

  Por quê: um nulo na F1 atual não refutaria a T.R.I. A F1 será redesenhada para testar uma previsão da T.R.I. fixada antes da coleta.
- **Suspensas até o desenho novo:** a T-036 (fonte), a T-039 (máquina) e a T-037 (TrueRNG). O dono não quer usar o computador pessoal 24 h por dia. O kit com máquina dedicada, TrueRNG, nobreak, cabo de rede e 2º disco ficou como **proposta**, sem decisão e sem compra.
- **Insumo do `/time-saberes` (8 áreas):** `pesquisa/intersecoes/2026-12-12 - sintonia, polo e fatores para o REG.md`.
  - Nenhuma fonte dá um "pico" com valor.
  - Quatro tradições independentes pedem um vivo preparado no circuito, e por elas a sala vazia é o controle.
  - O "polo" da analogia do dono com a transformada Z não está no aparelho; se existir, está no operador ou no protocolo.
  - Primeiro fator sugerido: o intervalo de descanso entre as chamadas, sorteado (testa a frase "a fonte se cansa").
  - Segundo fator: a intensidade da intenção em 3 níveis.
  - Uma 2ª pergunta (energia sexual canalizada) está em `pesquisa/intersecoes/2026-12-12 - energia sexual canalizada e o REG.md`. Nenhuma área a sustenta como mecanismo. O teste barato é a dupla com vínculo contra o indivíduo.

## 12/dez/2026: merge da `reestruturacao` na `main` (T-050)

- **Decidido pelo dono:** atualizar a `main` com o estado atual, sem revisão linha a linha ("não tem como eu revisar, pode atualizar o projeto como está agora").
- O lead abriu o PR #1 e o mesclou pelo GitHub com merge commit (9587083), preservando os 41 commits. Nada de push direto nem forçado na `main`.
- Por quê: a `main` pública ainda mostrava os contatos de terceiros e os PDFs/TXTs no topo. Depois do merge, conferido com `git ls-tree`: 0 contatos, 0 PDFs.
- Continua pendente a T-049: esses arquivos seguem no histórico antigo, e só o dono executa a limpeza.

## 11/dez/2026 (noite): token do GitHub isolado neste repositório

- **Decidido pelo dono, com a recomendação do `claude-code-specialist`.** O token é fine-grained e só alcança este repositório: Contents e Pull requests em Read and write, Metadata em Read-only, validade de 90 dias (até 11/mar/2027).
- O valor fica em `GH_TOKEN_REPO` no `.env`, que está no `.gitignore`; o nome da variável está no `.env.example`. O git usa o token por um credential helper local, que o dono configurou, e o `gh` por `.claude/bin/gh-projeto`.
- Por quê: a conta ativa do `gh` na máquina é outra e não tem acesso a este repositório. O token restrito evita trocar a conta global e não dá acesso aos outros repositórios.
- Teste: push e remoção de uma branch `teste-credencial` passaram, e `gh-projeto auth status` mostra a conta certa com o token mascarado.
- Quando vencer, o dono gera outro token com as mesmas permissões e troca o valor no `.env`.

## 11/dez/2026 (noite): push da branch e três decisões em aberto do dono

- **Push autorizado pelo dono:** a branch `reestruturacao` vai para o GitHub (T-033). A `main` não muda; o merge é do dono, pelo GitHub (T-050).
- **Os arquivos só de disco foram movidos pelo dono:** os TXT e PDF do PEAR foram para `fontes/ciencia/local/pear/` e os contatos para `_privado/`. As pastas antigas, vazias, foram removidas, e nada disso entra no git.
- **Três decisões ficam em aberto, com a recomendação do lead.** Nenhuma foi tomada ainda, e o dono decide quando puder:
  1. **Aprovar o Plano Mestre e o critério de fracasso** (T-034, T-035). O lead recomenda aprovar: o desenho da F1 (entrada abaixo) passou pelo auditor com ressalvas, sem bloqueio. O fracasso e o nulo se publicam.
  2. **Licença** (T-048). O lead sugere CC BY 4.0 para os textos e MIT para o código. Por quê: sem `LICENSE` ninguém pode reutilizar o material legalmente (T-031 depende disto).
  3. **TrueRNG v3 agora ou depois da F1** (T-037). A F1 não precisa dele (microfone, R$ 0), mas a entrega é o gargalo da F2.

## 11/dez/2026: desenho da F1 (Plano Mestre depois de 5 rodadas de auditoria)

Decidido pelo lead, por delegação do dono, e aprovado pelo `auditor-de-sinal` com ressalvas. O texto está em `plano/plano-mestre.md` §3.6, §3.8, §3.9 e §7.1; as contas estão em `analises/poder/regra_decisao_f1.py`.

- **A decisão usa só o Z_dec = S/√V_dec, com V_dec = max(V_bin, V_SIL, V_rand, V_TS).** A fronteira final é Z_dec ≥ 2,576 (α = 0,005). Por quê: o "maior dos dois p" com 1.000 time slides nunca chegaria à fronteira (contradição achada no teste S3). A maior das variâncias segura o falso positivo mesmo com autocorrelação do microfone.
- **A F1 não tem olhada intermediária** (T-150 resolvida, T-077 cancelada). Tudo abre no fim. Por quê: com a trava de tempo, a olhada deixaria parte dos dados legível no meio da coleta. Ela pode voltar na F2.
- **Cegamento por trava de tempo do drand (tlock, quicknet):** cada registro de ciclo é cifrado para a rodada do fim da coleta, e ninguém, nem o dono, tem a chave durante a coleta. Isso substitui o guardião de chave da T-042. Por quê: fecha o descarte preditivo por quem conhece a condição sorteada. O `engenheiro-pipeline` testou de verdade com o `tlock-js` 0.9.0: não decifra antes da hora e decifra offline depois.
- **Portão de validade antes das zonas.** Inclui:
  - a estatística T (PEDIDO e PERGUNTA perdidos contra o d do ciclo físico anterior, limiar 3);
  - um teto de 5 lacres sem registro de sorteio;
  - fsync do bloco e do log, cópia em outro dispositivo e regra de recuperação;
  - uma regra prévia para a falha da cifragem tlock.
- **Resíduo declarado:** um processo com root ou depuração na máquina de coleta consegue manipular o resultado. Na F1 a resposta é de procedimento (T-058); na F2, a estrutural, com uma segunda máquina.
- **Publicação:** todo resultado vai para o OSF, inclusive o nulo e o Inválido. Um positivo da F1 sai rotulado "não replicado", e nada é anunciado antes da replicação.

## 11/dez/2026: reorganização das pastas

- **Aprovada pelo dono.** São 70 `git mv`, arquivo por arquivo, com o histórico preservado. Estrutura nova:
  - `docs/` só em ordem de leitura (`1-teoria`, `2-experimento`, `3-aparelho-reg-v1`, `4-referencias`);
  - `plano/`, que é o que está vivo;
  - `pesquisa/`, que substitui `_analise/`;
  - `testes/agentes/`, `historico/` e `analises/`;
  - a pasta de dados futura passa a se chamar `dados/`.
  O de-para está em `memory/movimentacoes.md`.
- **A Lei de Ação e Reação fica em `docs/1-teoria/`** porque dá nome ao projeto. O protocolo fica em `docs/2-experimento/`.
- **Arquivos só de disco** (TXT e PDF do PEAR, contatos) passam para `fontes/ciencia/local/pear/` e `_privado/`. Quem move é o dono, porque as regras de proteção impedem o Claude de mexer neles. O `settings.json` ganhou deny de Edit no novo lugar, e o hook H1 barra qualquer caminho com `local/`.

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
