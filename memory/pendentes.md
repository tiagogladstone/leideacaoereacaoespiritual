# Pendentes

> O hook de SessionStart injeta as primeiras 60 linhas: este arquivo fica com no máximo 60.
> Backlog completo (159 tarefas, ondas 0 a 3, com dependências, entregáveis e origem): `_analise/03 - Backlog.md`. Plano: `_analise/02 - Plano Mestre.md`.
> Ao concluir, marque **feito** no backlog, risque aqui e registre em `sessoes.md` (decisão também em `decisoes.md`).

## Agora (branch `reestruturacao`)

Fila: T-013 → T-010 → T-033 (commit e push) → T-034 e T-035 (dono) → T-037 (dono) → T-019 a T-022 (agentes) → T-023 a T-025 (skills) → T-149 (selo antes de R\*). Feitas: T-001 a T-009, T-012 e T-014. Em andamento: acervo `fontes/` (T-010) e `/time-saberes` (T-011). Revisão do crítico (11/dez): itens **[crítico]** no backlog.

## Decisões que só o dono toma

- [ ] T-034 Aprovar o Plano Mestre e o backlog
- [ ] T-035 Aceitar o critério de fracasso antes de começar (nulo se publica)
- [ ] T-036 Começar com o microfone do Mac (R$ 0)
- [ ] T-037 Encomendar 1 TrueRNG v3 agora ou depois da F1 (entrega é o gargalo da F2)
- [ ] T-038 Congelar o REG-Schumann e a compra dos 31 itens
- [ ] T-039 Mac 24/7 por ~4 semanas ou Raspberry Pi
- [ ] T-040 Conta no OSF; pré-registro público ou com embargo; nome do dono público ou não
- [ ] T-041 Chave da API no `.env` (o dono cola o valor) e teto de gasto. A F1 não depende dela (o banco sai do `/time-saberes`)
- [ ] T-042 Quem guarda a semente e a chave de injeção fora da máquina
- [ ] T-043 Banco de chamadas: evocação nominal de mortos sim ou não; Umbanda só com praticantes
- [ ] T-044 Fazer a Trilha M (8 semanas); usar wearable ou não
- [ ] T-045 Separar publicamente o REG da TCI e reposicionar o README (executa na onda 2)
- [ ] T-046 Divulgação e campanha de e-mail só depois da F1 publicada; decidir se o recrutamento do Oráculo do Livro é exceção
- [ ] T-047 `/time-saberes` com 6 ou 8 áreas
- [ ] T-048 **Licença**: sugestão de CC BY 4.0 (docs) e MIT (código). Sem `LICENSE`, ninguém reutiliza legalmente
- [ ] T-049 **Limpeza do histórico público**: contatos e PDFs seguem nos commits antigos; exige `git filter-repo` e push forçado na `main`, só o dono executa
- [ ] T-050 Revisar e fazer o merge da `reestruturacao` no GitHub
- [ ] T-051 Mover o repositório para fora do Google Drive · T-052 `_privado/`: negar também a leitura?
- [ ] T-053 **Toolchain do firmware** (`arduino-cli` ou PlatformIO): congelada com o REG, só volta na F5
- [ ] T-158 Instalar o cliente `ots` (OpenTimestamps): sem ele o `/selar` deixa o recibo pendente

## Onda 0: alicerce (o que falta)

- T-013 registrar Nostradamus (`fontes/esoterismo/pd/nostradamus/` + `local/nostradamus/`) e corrigir links · T-010 fechar `fontes/` (6 `INDICE.md` existem; tirar aviso obsoleto, conferir contagem)
- T-015 bibliotecário (`pesquisador-de-pensadores` + `/pesquisar`) · T-016 fechar o `/time-saberes` (6 ou 8; nenhum PDF em `pd/`) · T-148 `GENEALOGIA.md` e `GLOSSARIO.md` · T-017 testar os 6 casos de 1c §6
- T-019 `metodologo-reg` · T-020 `engenheiro-pipeline` · T-021 `analista-reg` · T-022 `auditor-de-sinal` (criar num turno, spawnar no seguinte)
- T-023 testar `context: fork` × `Agent(fork)` · T-024 `/selar` · T-025 `/controle-de-qualidade` · T-026 `/atualizar-memoria`
- T-018 doc do Claude Code atualizada · T-027 hooks H4 e H6 · T-028 `.claude/rules/`
- T-029 `CLAUDE.md` (tabela de agentes; missão no Porteiro) · T-030 `requirements.txt` · T-031 `LICENSE` (após T-048)
- T-032 decisões em `decisoes.md` + auto-memory · T-033 commit e push da branch

## Onda 1: primeiro experimento (F0 + F1 com microfone, Trilha M)

- Desenho: T-149 selo antes de R\* (OpenTimestamps não tem precisão de 60 s) · T-054 fonte única de parâmetros · T-055 modelos rivais, árvore e encerramento · T-151 multilimiar no microfone
- Pipeline: T-056 daemon com `os.urandom` · T-057 drand com assinatura · T-058 selo (carimbo decidido em T-149) e rejeição de ciclo tardio · **T-156 cegamento do log** (condição, direção e chamada não ficam em claro até a abertura)
- Fonte: T-059 leitor do microfone · T-060 calibração (AGC, autocorrelação; plano B webcam) · T-061 health tests · T-062 injetor cego
- Análise: T-063 analisador novo · T-064 exame de admissão (100 injeções) · **T-157 exame medido em experimentos nulos** (5.000 dão 94% de chance de pegar falso positivo 2×) · T-065 hook H5 · T-066 aposentar `analise_dados.py` e `reg_server.py` · T-067 `validar_aleatoriedade.py` · T-068 `data/`
- Skills: T-069 `/status-cego` (nunca mostra Z) · T-070 `/abrir-lacre` (só o dono dispara) · T-150 mecanismo da olhada do dia 6 (chaves fora da máquina)
- Pré-registro: T-071 banco de ~40 chamadas · T-072 texto do OSF · T-073 parecer do auditor · T-074 selar e publicar
- Coleta: T-075 Mac 24/7, sem som de saída · T-076 10 dias · T-077 olhada no dia 6 · T-078 abertura no dia 15 · T-079 publicar qualquer resultado · T-080 decidir F1 → F2
- Trilha M: T-081 protocolo · T-152 diário, sorteio e script · T-082 8 semanas (dono)

## Itens técnicos antigos

Foram para o backlog (tabela no fim de `_analise/03 - Backlog.md`): bug do `analise_dados.py` (T-063/T-064/T-066), viés do limiar 2048 (T-140), `reg_server.py` (T-066), firmware (T-139), compras (T-038/T-143), bobina (T-141), `firmware/`, `data/`, fonte única e PDFs por citação (T-139, T-068, T-054, T-114).
