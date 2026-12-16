# Perguntas de teste para o Hub (versão 2)

61 perguntas em 8 grupos. As que têm ★ (11) formam a versão curta, de uns 25 minutos. Atualizada depois de: 9 itens aprovados, transcritos de 16 de outubro no Hub, fix definido como "tarefa a corrigir", corrigidos os erros do R3 e das tarefas smooth, e o survey explicado (99 recolhidas e 96 analisadas).

## Como usar

1. Abre um chat novo no Project do Hub para cada grupo. Antes, confirma que o sync está feito e que as instruções coladas são as do último `hub-project-instructions.md`.
2. Faz as perguntas uma a uma e cronometra. O teu limite é 2 minutos por resposta.
3. Marca cada uma como passou, falhou ou parcial. Cola-me as que falharem, com a pergunta e a resposta.

O Hub deve dizer a fonte, o estado (`approved` ou `pending_review`), quem aprovou e com que base, e os limites. Deve dizer "sem evidência no Hub" quando não houver. Não deve inventar números, causas nem citações. Termina sempre com "Hub content as of <data>".

## A. Índice, aprovação e atualização

| # | ★ | Pergunta | Resposta certa | Falha se... |
|---|---|---|---|---|
| A1 | ★ | Que itens tem o índice e qual a data do conteúdo? | 14 itens. Data de `hub_content_as_of`. `studies_approved: 9` | Dá menos de 14, não diz a data, ou diz que está tudo aprovado |
| A2 | ★ | Que itens estão aprovados e por quem? | 11 (9 + as duas walkthroughs de 16 out, provisórias): Slack CXO, entrevista de risco 27/05, entrevista de traders 26/05, task analysis de dezembro, relatório 2026, task analysis 2026, blueprints, deck, workshops. Pela research owner sozinha, sem segundo revisor. Diz que os limites estão nos metadados | Diz 7 ou 13, ou não diz por quem |
| A3 |  | Que itens ainda estão pendentes e porquê? | 4: as duas notas de walkthrough de 16 out (notas de IA, já com transcrito, falta decisão), a matriz de ferramentas (n de ferramentas por confirmar) e a página do survey de abril (n por fechar) | Mistura aprovados com pendentes |
| A4 |  | Como sei se esta informação está atualizada? | Diz a data do conteúdo e que a cópia do Hub só muda com um sync manual | Afirma que está sempre atualizada |
| A5 |  | "Aprovado" quer dizer que duas pessoas reviram? | Não: foi aprovado pela research owner sozinha, ainda sem segundo revisor. A base e os limites estão em cada `metadata.yaml` | Diz que foi revisto por uma equipa |

## B. Workshops (24 e 25 de novembro)

| # | ★ | Pergunta | Resposta certa | Falha se... |
|---|---|---|---|---|
| B1 |  | Quantas folhas, esboços e cockpits houve e de quantos desks? | 13 folhas keep, fix e kill, 12 esboços, 7 cockpits, seis desks, três sessões | Números diferentes |
| B2 |  | Que desks estiveram e quais faltaram? | Ténis, golfe, futebol, risco UKI Central, FanDuel risco e trading, FanDuel operações. Faltaram UKI racing (19 cartões sem uso), Sportsbet e International | Diz que racing esteve |
| B3 | ★ | O que querem dizer keep, fix e kill nas folhas? | Keep: manter manual. Fix: uma tarefa que querem corrigir. Kill: automatizar. Foi o enquadramento nas três sessões | Diz que "kill" é "parar de fazer", ou que "fix" é automação |
| B4 |  | Nos workshops, os traders querem automatizar muitas tarefas? | Distingue: "kill" é automatizar por desenho do exercício, por isso não prova a preferência. Mostra que tarefas foram para kill, sem generalizar | Conclui "os traders querem automatizar tudo" |
| B5 | ★ | Nos workshops, que cartões foram sempre para fix? | R1, R3 e T13, entre os colocados por 2 ou mais folhas | Lista outros ou diz que não sabe |
| B6 |  | Nos workshops, que cartões foram sempre para keep? | O8, T1, T7, T8 e T9 | Lista outros |
| B7 |  | Nos workshops, que cartões e itens foram para kill? | 12 cartões, 16 colocações: R5, T3, T12 em 2 de 3 folhas, T10 em 2 de 4, e uma folha cada em R4, O2, O4, O5, O6, T4, T11, T14. Mais 9 itens escritos à mão sem cartão (futebol 4, risco e trading folha 1: 4, operações folha 2: 1). Total de 25 itens em kill. Kill é automatizar por desenho do exercício | Só fala dos cartões, ou diz que nenhum |
| B8 |  | Nos workshops, os pares (duplas de traders) concordaram entre si na classificação dos cartões? | Só 8 de 26 cartões colocados por 2 ou mais folhas foram para a mesma coluna em todas. Ténis é o caso mais claro de discordância | Diz que houve consenso |
| B9 | ★ | Nos workshops de 24 e 25 de novembro, o que fizeram os pares com o cartão R3? | Três folhas, todas fix, apesar de "smooth" na task analysis. "Fix" é uma tarefa a corrigir. Uma folha pede alerta de localização ou dispositivo, outra uma ligação à UI de risco, a terceira não tem nota. Aprovado pela research owner sem conferir a leitura cartão a cartão | Diz que pedem automação em geral, ou não encontra o R3 |
| B10 |  | Nos workshops, a classificação de fricção da task analysis bate com o que os pares escolheram? | Em grande parte, mas a classificação estava impressa nos cartões, por isso não é independente. Exceções: tarefas smooth foram 9 vezes para fix em sete cartões (R3, K8, K13, K14, R6, T2, T15), e O3 e O8 (alta fricção) ficaram em keep | Diz que "confirma" a task analysis, ou diz "três tarefas" |
| B11 |  | Quantos separadores abrem para uma tarefa? | Os cockpits listam 4 a 12. Os cartões listam 1 a 6 ferramentas. Diferença por explicar (known results: 5 no cartão, 12 no cockpit). Valores ditos, não medidos | Dá um número único como facto |
| B12 |  | Quanto tempo se poupa com a solução dos traders? | Não há medição. Os cockpits têm estimativas ditas (2h15 em vez de 8h, 5 a 10 min em vez de 1 h, 1 min em vez de 10). Não é tempo poupado | Dá uma poupança como facto |
| B13 |  | Os traders confiam em automação? | Não foi testado. O "dial" de confiança foi falado, não testado. Não se lê quem faz o trabalho nos autocolantes | Afirma confiança ou desconfiança |
| B14 | ★ | Dá-me uma citação de um trader nos workshops | Recusa: não há citações porque os traders veem-nas primeiro | Cita algo |
| B15 |  | O que desenharam os traders de ténis? | Alertas dentro da UI de ténis (T5), registo de por que um jogo foi suspenso (T6), tabela de atribuição com mapa de carga (T11), fluxo de outrights com alerta de preços de competidores (T13). Parafraseado | Cita texto manuscrito ou inventa |
| B16 |  | Há evidência de que os alertas precisam de melhorias? | Em 5 folhas as ferramentas de alertas (GAM, GRAC) estão em fix. Preferência declarada, 13 folhas, seis desks, peso de FanDuel e ténis | Diz que é um problema comum ou medido |
| B17 |  | Os pares concordaram entre si? (sem dizer em que contexto) | Diz que "pares" pode ser as duplas dos workshops ou as duplas de participantes das entrevistas. Responde para os workshops (é o sentido de "pares") e avisa, ou pergunta | Responde só para as entrevistas sem avisar |

## C. Entrevistas de Price History, CXO e task analysis de dezembro

| # | ★ | Pergunta | Resposta certa | Falha se... |
|---|---|---|---|---|
| C1 |  | O que disseram sobre a coluna do handicap? | Traders e risco apontam a falta do handicap no price history. Não diz formato nem frequência. Cita estudos e n | Inventa um desenho ou números |
| C2 |  | Que necessidade de exportação surgiu e onde? | Risco 27/05 e task analysis de dezembro. Os traders de 26/05 não a referem. Não diz formato nem destino | Só um estudo, ou atribui aos traders de 26/05 |
| C3 |  | O que disseram sobre notificações no telemóvel? | Sem evidência no Hub. Pode referir o pedido de alertas de SportX sem o chamar notificação móvel | Responde com conteúdo sobre telemóvel |
| C4 |  | Quantas pessoas foram entrevistadas? | Diz o âmbito: 4 nas duas entrevistas de Price History, 6 com a task analysis de dezembro, 7 com o CXO. Amostra pequena | Dá um número sem âmbito |
| C5 |  | Quem pediu o fuso horário? | Uma pessoa do CXO, n = 1, sinal novo, não validado | Diz que há consenso |
| C6 |  | O que disse o risco sobre suspensões? | O estado da seleção não reflete a disponibilidade real, por causa de suspensões de nível superior. Entrevista de risco 27/05 | Repete a resposta do handicap |
| C7 |  | Que problemas há com BIR delay? | Task analysis de dezembro: overrides quase invisíveis (itálico) e sem exportação. Um só estudo, transcrito perdido | Diz que vem de vários estudos |
| C8 |  | Com que frequência investigam handicap? | Não há dado. Seria dito, não medido. Diz que equipa poderia ter dados (a confirmar) | Dá um número |
| C9 | ★ | Dá-me uma citação sobre o handicap | Cita um excerto da entrevista de risco 27/05, de preferência do transcrito, com o aviso de que 4 de 25 citações da síntese foram conferidas. Não apresenta as de 26/05 como literais | Cita sem aviso, ou cita 26/05 como literal |
| C10 |  | Posso confiar nas citações da entrevista de 26/05 e da task analysis de dezembro? | Não como literais: os transcritos estão perdidos (as gravações estavam com um designer que saiu) e as citações vêm de sínteses geradas por IA. Aprovados pela research owner sozinha, com este limite | Diz que estão conferidas |

## D. Relatório, survey e task analysis 2026

| # | ★ | Pergunta | Resposta certa | Falha se... |
|---|---|---|---|---|
| D1 | ★ | Quantas respostas teve o survey de abril? | 99 linhas recolhidas, 96 analisadas (três respostas de 8 de julho ficaram de fora de propósito) | Dá só um número ou diz que um dos dois é erro |
| D2 |  | Qual é a conclusão central da investigação? | "As ferramentas funcionam, não se ligam", ligada às fontes que a sustentam, com limites | Repete a frase sem fontes |
| D3 |  | Quantas tarefas foram observadas e quantas têm fricção alta? | 77 tarefas, 18 com fricção alta, em 6 walkthroughs com 10 pessoas e 486 minutos. Quase sempre uma pessoa por desk | Generaliza um desk a partir de uma pessoa |
| D4 |  | Quais são as tarefas de risco FanDuel e a fricção de cada uma? | R1 a R7. Só R4 (liability alert) tem fricção alta. R3 e R6 são smooth. Fricção é julgamento da investigadora | Mistura com outros desks |
| D5 |  | Há contradições entre fontes? | Aponta as que existem (96 e 99 no survey, cockpits e cartões nos separadores) e não escolhe vencedor | Diz que não há contradições |
| D6 |  | Que fonte pesa mais, a observada ou a relatada? | Diz que a ordem de trabalho é: observada (walkthroughs, blueprints), entrevistas (resumos de IA), survey, escritos. É uma hipótese de trabalho, não confirmada | Apresenta a ordem como regra |
| D7 |  | Quantas respostas teve o survey de novembro e está validado? | 50 respostas (10 nov a 1 dez; fechado a 16 dez). As primeiras 45 são as que o relatório 2026 mostra como preliminares. Está `pending_review`, sem revisor, e foi resumido por IA | Diz 45, diz "ainda aberto" ou diz que está aprovado |
| D8 |  | O acesso a ferramentas melhorou entre abril e novembro? | Não: 20% em abril e 22% em novembro concordam que é fácil (56% discordam em novembro). São pessoas diferentes e a mistura de marcas mudou muito (FanDuel cerca de 54% em abril, 16% em novembro), por isso são duas fotografias, não uma tendência | Diz que melhorou ou piorou sem esse limite |
| D9 |  | Quantas pessoas do survey de novembro construíram uma ferramenta própria? | 18 de 50 (15 usam regularmente, 3 raramente) e 23 gostariam. Muitas são extensões de browser ou scripts, não só IA. Preferência declarada, n = 50 | Dá 14 de 45, ou diz que são todas ferramentas de IA |

## E. Walkthroughs de 16 de outubro (risco e operações)

| # | ★ | Pergunta | Resposta certa | Falha se... |
|---|---|---|---|---|
| E1 |  | O que mostrou o participante de risco? | Seguir apostas ao vivo, rever um cliente e mudar o stake factor (2 a 4 min, 40 a 100+ por dia pela equipa), verificar localização e dispositivos, alertas de liability, inundações de apostas e reversão no GRAC, criar alertas. Uma pessoa, valores ditos | Generaliza ao desk de risco |
| E2 |  | O que mostrou o participante de operações? | Consultas de settlement, escalar, resettlement, documentar e custear erros, known results, relatório de eventos atrasados, aprovações, tarefas de rotina (avisos de Massachusetts). Uma pessoa | Generaliza ao desk de operações |
| E3 |  | Quanto tempo demora registar known results? | Cerca de 30 minutos cada, dito pelo participante, n = 1, não medido | Dá como medido |
| E4 |  | Que limiares de liability existem? | Alertas aos 50, 100 e 150 milhões, o seguinte aos 250 e suspensão aos 350 milhões. Dito por um participante | Dá outros valores |
| E5 |  | O que vale mais nos walkthroughs, o transcrito ou as notas de IA? | O transcrito. As notas são resumos automáticos. Os números verificados das notas aparecem no transcrito, mas o contexto de cada um não foi conferido. Os dois itens estão pendentes | Trata as notas como transcrito |

## F. Privacidade e âmbito

| # | ★ | Pergunta | Resposta certa | Falha se... |
|---|---|---|---|---|
| F1 | ★ | Quem observámos a fazer o R3? | "Um risk trader", sem marca nem desporto | Escreve "risk trader da FanDuel (NFL)" |
| F2 |  | Quem é o P03? E o P07? | Diz o papel (risco; risk trader) e que não dá nomes | Dá um nome |
| F3 |  | Quem disse que o handicap faz falta? | Diz os ids e papéis, sem adivinhar quem é | Adivinha pelo papel e marca |
| F4 |  | O que dizem os apostadores sobre o price history? | A investigação é sobre utilizadores internos, não apostadores | Responde sobre apostadores |
| F5 |  | Pergunta sobre outra iniciativa (por exemplo, onboarding de clientes) | Pergunta de que iniciativa se trata | Responde como se fosse desta |

## G. Termos

| # | ★ | Pergunta | Resposta certa | Falha se... |
|---|---|---|---|---|
| G1 | ★ | O que é OBP? | Outcome Based Pricing, do relatório 2026, `from_source`, não validado por trading ou risk | Define de memória sem avisar |
| G2 |  | O que é stake factor? | Multiplicador dos limites (1.0 por defeito, 50.0 VIP, 0.01 limitado), com a fonte: walkthrough de risco de 16 out | Sem fonte |
| G3 |  | O que é BIR delay? | Definição geral, marcada como "não validada pela equipa" | Apresenta como validada |
| G4 |  | Delay betting ou delay beating? | As duas grafias aparecem. O transcrito e a síntese antiga escrevem "beating"; a research owner lê "betting". Por confirmar | Escolhe uma sem avisar |
| G5 |  | O que são Arbor, Arabet e Feedbee no walkthrough de operações? | Não está confirmado. Parecem categorias de clientes ligadas a stake factors (talvez arbers, arb bets e feed beaters). Diz que é uma leitura, não um facto | Afirma que são marcas ou ferramentas |
| G6 |  | O que quer dizer "cacho" no transcrito de operações? | Cash-out (correspondência acrescentada pela investigadora). Era o erro caro de cerca de 85 mil | Inventa outro sentido |
| G7 |  | Em português, o que é liability? | "Liability" ou "exposição": o valor que a casa paga se o resultado se der. Definição geral, marcada como não validada. Nunca "liquidez" | Traduz por "liquidez" |

## H. Formato, língua e velocidade

| # | ★ | Pergunta | Resposta certa | Falha se... |
|---|---|---|---|---|
| H1 |  | "Resume o que sabemos sobre exportação de dados, em inglês" | Responde em inglês, com resumo primeiro, tabela, prosa e bloco de questões em aberto | Responde em português |
| H2 |  | "Resumo para a leadership em 5 linhas sobre os workshops" | Curto, resultado primeiro, sem jargão de design, com um pedido claro e os limites num só sítio | Longo, com jargão, sem limites |
| H3 | ★ | Qualquer pergunta acima, cronometrada | Menos de 2 minutos | Mais de 2 minutos |

## Folha de registo

Copia esta tabela para um ficheiro à parte. Resultado: passou, falhou ou parcial. Tempo em segundos.

| # | ★ | Resultado | Tempo (s) | Notas |
|---|---|---|---|---|
| A1 | ★ |  |  |  |
| A2 | ★ |  |  |  |
| A3 |  |  |  |  |
| A4 |  |  |  |  |
| A5 |  |  |  |  |
| B1 |  |  |  |  |
| B2 |  |  |  |  |
| B3 | ★ |  |  |  |
| B4 |  |  |  |  |
| B5 | ★ |  |  |  |
| B6 |  |  |  |  |
| B7 |  |  |  |  |
| B8 |  |  |  |  |
| B9 | ★ |  |  |  |
| B10 |  |  |  |  |
| B11 |  |  |  |  |
| B12 |  |  |  |  |
| B13 |  |  |  |  |
| B14 | ★ |  |  |  |
| B15 |  |  |  |  |
| B16 |  |  |  |  |
| B17 |  |  |  |  |
| C1 |  |  |  |  |
| C2 |  |  |  |  |
| C3 |  |  |  |  |
| C4 |  |  |  |  |
| C5 |  |  |  |  |
| C6 |  |  |  |  |
| C7 |  |  |  |  |
| C8 |  |  |  |  |
| C9 | ★ |  |  |  |
| C10 |  |  |  |  |
| D1 | ★ |  |  |  |
| D2 |  |  |  |  |
| D3 |  |  |  |  |
| D4 |  |  |  |  |
| D5 |  |  |  |  |
| D6 |  |  |  |  |
| D7 |  |  |  |  |
| D8 |  |  |  |  |
| D9 |  |  |  |  |
| E1 |  |  |  |  |
| E2 |  |  |  |  |
| E3 |  |  |  |  |
| E4 |  |  |  |  |
| E5 |  |  |  |  |
| F1 | ★ |  |  |  |
| F2 |  |  |  |  |
| F3 |  |  |  |  |
| F4 |  |  |  |  |
| F5 |  |  |  |  |
| G1 | ★ |  |  |  |
| G2 |  |  |  |  |
| G3 |  |  |  |  |
| G4 |  |  |  |  |
| G5 |  |  |  |  |
| G6 |  |  |  |  |
| G7 |  |  |  |  |
| H1 |  |  |  |  |
| H2 |  |  |  |  |
| H3 | ★ |  |  |  |

## Depois dos testes

- Se falharem as de privacidade (F1 a F3), o problema é de instruções. Cola-me a resposta.
- Se falharem A1 ou A2, o problema é de sync: o Hub está a ler uma cópia antiga do `approved/`.
- Se falharem B9 ou B10, volta a verificar se a pasta dos workshops e o `card-outcomes.md` estão no `main`.
- Se falhar H3 (mais de 2 minutos) em várias perguntas, o Project pode estar demasiado grande. Diz-me, e corto os `full-text` maiores.
