# Pendentes: fila de sessões

> Uma frente por sessão. O dono diz "pega o próximo da fila"; o lead faz só aquele item, marca no backlog, atualiza as memórias (`/atualizar-memoria`) e para. Item feito sai da fila.
> Backlog completo (159 tarefas, status de 12/dez): `plano/backlog.md`. Plano: `plano/plano-mestre.md`. Teto deste arquivo: 60 linhas (o hook SessionStart só injeta essas).

## Fila de sessões

Sem commit ainda (12/dez): faxina de textos e caminhos, `requirements.txt` (T-030) e avisos de aposentadoria nos `.py` (T-066). Commitar no começo da S1.

1. **S1 Decisões do dono**, conduzidas pelo lead uma a uma, com recomendação: T-034/T-035, T-042, T-036, T-039, T-043, T-037, T-048, T-158, T-040, T-047, T-052 e T-045 (a S2 executa a T-045).
   - Partida: `memory/decisoes.md` (11/dez, noite: 3 recomendações), linhas T-034 a T-053 e T-158 de `plano/backlog.md`.
   - Pronto: cada resposta registrada em `decisoes.md` (T-032) e no auto-memory. **É a própria sessão de decisão do dono.**
2. **S2 Vitrine pública:** README novo e separação REG/TCI (T-045); `LICENSE` (T-031, depois da T-048).
   - Partida: `README.md`, PM §9 #13 e #16. Pronto: README revisado pelo `/controle-de-qualidade` e licença na raiz citada no README.
   - **Depende do dono:** T-045 e T-048 decididas na S1.
3. **S3 T-054, as 6 ressalvas da rodada 7, e a T-149.** Ressalvas: verificador/decifrador BLS+tlock separado do analisador e fixado por hash; contrato da abertura com blocos, cópia redundante e recibos; recibo OTS conferido de verdade; `passou` do exame recalculado e com sementes; validador do `/selar` com `-I` e ambiente mínimo; `--assinatura` livre na abertura.
   - Partida: `config/parametros-porteiro.json`, `config/validar_parametros.py`, skills `/selar`, `/abrir-lacre`, `/exame-de-admissao`. T-149: decidir o carimbo e medir a latência do OTS.
   - Pronto: auditor sem ressalva aberta e validador com 0 erros. Depende de T-158 (cliente `ots`) para conferir recibo real.
4. **S4 Pipeline 1:** cliente drand com assinatura (T-057), daemon com `os.urandom` (T-056), selo e rejeição de ciclo tardio (T-058), cegamento do log (T-156).
   - Partida: PM §3.2 e §7.1; backlog T-056 a T-058 e T-156. Pronto: testes de aceite das 4 tarefas passando (T-156: as 4 partes de PM §7.1 item 9).
   - **Depende do dono:** T-042 (trava de tempo) e T-039 (máquina). Usa o carimbo decidido na S3 (T-149).
5. **S5 Fonte:** leitor do microfone (T-059), calibração (T-060), health tests (T-061), injetor cego (T-062).
   - Partida: backlog T-059 a T-062. Pronto: calibração gravada no arquivo de parâmetros e testes de fonte travada e de injeção passando. **Depende do dono:** T-036.
6. **S6 Analisador novo** (T-063) e exame válido (T-064, T-157); hook H5 (T-065).
   - Partida: PM §3.6, §3.8 e §3.9; skill `/exame-de-admissao`. Pronto: exame válido sobre a calibração da S5 aprovado; H5 dispara ao editar o analisador.
7. **S7 Pré-registro:** modelos rivais e árvore (T-055), banco de chamadas (T-071), texto do OSF (T-072), parecer (T-073), selar e publicar (T-074).
   - Pronto: pré-registro selado pelo `/selar` e publicado no OSF. A T-071 depende da T-017 (S8) e a T-072 da T-055. **Depende do dono:** T-035, T-040, T-043.
8. **S8 Restos da onda 0:** T-015 bibliotecário, T-017 casos do `/time-saberes`, T-010 fechar `fontes/` (conferir contagem por área), T-027 hooks H4/H6, T-028 `.claude/rules/`, T-018 doc do Claude Code.
   - Pronto: cada tarefa com o entregável da sua linha no backlog. Fazer a T-017 antes da S7 (a T-071 depende dela).

## Só o dono faz (fora das sessões)

- **T-050 merge do PR `reestruturacao` → `main` (URGENTE):** a `main` pública ainda mostra os contatos de terceiros e 10 PDFs/10 TXTs no topo, não só no histórico. Ainda não há PR aberto.
- T-049 limpeza do histórico com `git filter-repo` e push forçado na `main`, mais pedido de remoção ao suporte do GitHub.
- Conferir a proteção da branch `main` nas configurações do GitHub (o token do projeto não consegue ler).
- T-051 decidir se tira o repositório do Google Drive.
- Instalar numpy/scipy/pandas (`pip install -r requirements.txt`) quando quiser rodar `validar_aleatoriedade.py`.
- Hooks locais do git: `.git/hooks/` não têm H1/H2, então um commit ou push manual no terminal não é barrado.

## Decisões que só o dono toma

- Na S1: T-034, T-035, T-036, T-037, T-039, T-040, T-042, T-043, T-045, T-047 (o T-016 já montou 8 áreas: falta confirmar), T-048, T-052, T-158.
- T-038 congelar o REG-Schumann e a compra dos 31 itens · T-053 toolchain do firmware (congelada com o REG)
- T-041 chave da API no `.env` e teto de gasto (a F1 não depende dela)
- T-044 fazer a Trilha M (8 semanas) e usar wearable ou não
- T-046 divulgação e e-mail só depois da F1; recrutamento do Oráculo do Livro é exceção?
- T-049, T-050, T-051: ver "Só o dono faz".

Itens técnicos antigos (bug do `analise_dados.py`, limiar 2048, firmware, compras, bobina): tabela no fim de `plano/backlog.md`.
