# Ressonância estocástica: Benzi (1981), Gammaitoni et al. (1998), Stocks (2000): ficha

- **Referências** (título, periódico, volume, páginas e ano conferidos no Crossref):
  - Benzi, R.; Sutera, A.; Vulpiani, A. "The mechanism of stochastic resonance". *J. Phys. A* 14(11):L453-L457, 1981. doi:10.1088/0305-4470/14/11/006
  - Gammaitoni, L.; Hänggi, P.; Jung, P.; Marchesoni, F. "Stochastic resonance". *Rev. Mod. Phys.* 70(1):223-287, 1998. doi:10.1103/RevModPhys.70.223
  - Stocks, N. G. "Suprathreshold Stochastic Resonance in Multilevel Threshold Systems". *Phys. Rev. Lett.* 84(11):2310-2313, 2000. doi:10.1103/PhysRevLett.84.2310
- **Licença:** protegidas. O Crossref registra licença padrão do APS (Gammaitoni, Stocks) e nenhuma licença livre (Benzi). Só ficha no git.
- **Cópia local:** nenhuma dos três. **Lacuna.** A revisão em acesso aberto que está no corpus é McDonnell e Abbott (2009), CC BY: `pd/mcdonnell-abbott-2009-plos-comput-biol-what-is-stochastic-resonance.txt`.
- **Verificação:** `[corpus]` só para McDonnell e Abbott (lido); os três acima são `[via secundária]`, de `pesquisa/intersecoes/sinal-fraco-em-ruido.md` (seção 1.6, linhas 68-72; R7 e R8). Não li nenhum dos três.

## Pontos relevantes
- McDonnell e Abbott, definição ampla: ressonância estocástica ocorre quando aumentar o ruído melhora uma métrica de transmissão ou detecção em vez de piorá-la; depende de não linearidades e de parâmetros "suboptimal" (`pd/mcdonnell-abbott-2009-...txt:8`).
- O termo foi usado pela primeira vez no contexto de processamento de sinal com ruído em 1980 por Benzi, como mecanismo para a periodicidade das eras glaciais; a explicação para as eras glaciais continua em debate (`pd/mcdonnell-abbott-2009-...txt:29, 35`).
- Debate de definição: o caso clássico (sinal periódico, fraco e sublimiar num sistema biestável) foi ampliado para qualquer "noise benefit" (`pd/mcdonnell-abbott-2009-...txt:35, 39`). Isso importa porque "ressonância" aqui não é a "ressonância" de outras tradições (REGRAS.md 2.2, falso cognato).
- Limite (projeto): para detector ótimo de sinal conhecido em ruído gaussiano, mais ruído não ajuda; a ressonância estocástica ajuda detectores não ótimos, como limiar mal posicionado (`sinal-fraco-em-ruido.md:72`, `[não lido]`).
- Stocks (2000), via projeto: num conjunto de elementos com limiar e ruídos independentes o ruído aumenta a informação mesmo com sinal supralimiar (`sinal-fraco-em-ruido.md:71`).

## Para as perguntas do projeto
- (P8, P5) Teste barato do mecanismo no comparador do REG: variar a tensão de limiar e o ruído (`sinal-fraco-em-ruido.md`, R7). Vários REGs em paralelo (R8). Confiança do método no campo: estabelecida; aplicação a um canal intencional: especulativa.

## Cuidados
- Não confundir ressonância estocástica (ruído ajuda um detector) com o "ruído amplifica a intenção" de leitura esotérica.
