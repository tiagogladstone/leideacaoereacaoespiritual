# Pendentes

> Os itens mais importantes ficam no topo: o hook de SessionStart injeta as primeiras 60 linhas deste arquivo em toda sessão.
> Ao concluir um item, risque-o aqui e registre a conclusão em `sessoes.md`. Se envolveu decisão, registre também em `decisoes.md`.

## Agora: reestruturação (branch `reestruturacao`)

1. **Etapa 2 (organizar)**: em revisão pelo lead. O push da branch fica com o lead. O dono olha no GitHub e faz o merge.
2. **Backlog**: transformar TODOS os achados em tasks (`_analise/00 - Mapa do Projeto.md`, as três avaliações `1b`, `_analise/pensadores/`) e executar em ondas, ponto a ponto.
3. **Etapa 3 (agentes e skills)**: criar em `.claude/agents/` e `.claude/skills/` do PROJETO depois do backlog. Preencher a tabela de agentes no `CLAUDE.md`.
4. **Etapa 4**: sincronizar com o GitHub (push da branch e merge pelo dono).

## Decisões que só o dono toma

- [ ] **Licença**: sugestão de CC BY 4.0 para a documentação e MIT para o código. Sem `LICENSE`, ninguém pode reutilizar o projeto legalmente.
- [ ] **Limpeza do histórico público**: contatos e PDFs continuam nos commits antigos. Limpar exige `git filter-repo` e push forçado na `main`, e só o dono pode executar.
- [ ] **Toolchain do firmware**: instalar `arduino-cli` ou PlatformIO para compilar o firmware pela primeira vez.
- [ ] **Divulgação**: agente e campanha de e-mail só depois que houver dados de calibração.

## Técnico: o que trava o experimento (do mapa, seção 4.3)

- [ ] `analise_dados.py`: a análise por condição usa `index // 200` em linhas não contíguas e fabrica Z de -5 a -40 com dados aleatórios. Reescrever e testar com dado sintético nulo (deve dar Z≈0) e com efeito injetado (deve ser recuperado).
- [ ] Viés do bit: limiar fixo em 2048 com o centro do ADC perto de 2000 gera um Z falso enorme. Desviesar com XOR ou von Neumann.
- [ ] `reg_server.py`: não grava a condição (HI/LO/BL) no CSV, não detecta pacote perdido e mostra o Z ao vivo.
- [ ] Firmware: nunca foi compilado. Defeitos encontrados na leitura: estouro de buffer quando está offline, ADC/DAC dentro de ISR, SD aberto a cada amostra, timestamp não monotônico. Tirar do `.md` e levar para `firmware/`.
- [ ] Dimensionamento: refazer a análise de poder com o efeito do PEAR e com o efeito menor do PortREG.
- [ ] Pré-registro: hipótese nula, desfecho primário único, alfa, regra de parada, critério de sucesso **e** de fracasso. Publicar antes da coleta.
- [ ] Compras: 2 de 33 itens recebidos (`docs/6 - Projeto Tecnico/Controle de Compras.xlsx`).
- [ ] Controles de artefato da bobina de 7,83 Hz: mesmo trilho de alimentação do ADC, batimento com o DAC, Wi-Fi dentro da gaiola.

## Organização (restante)

- [ ] `requirements.txt` (pandas, numpy, scipy, matplotlib, com as versões testadas)
- [ ] Pasta `firmware/` com `.ino` ou `platformio.ini` e o core do ESP32 fixado
- [ ] Pasta `data/` (raw, calibração, sessões) com política de publicação e hash
- [ ] Fonte única dos parâmetros do experimento (taxa, trial, custo, comandos): hoje estão divergentes entre os docs
- [ ] Substituir os PDFs retirados do git por citação e link para a fonte oficial nos `.md` de `docs/7`
