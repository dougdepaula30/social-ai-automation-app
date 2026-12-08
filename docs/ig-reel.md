> Fonte original: https://github.com/Jakeschincariol/instagram-agent-skill — skills/ig-reel/SKILL.md e skills/ig-reel/hooks.json — conteúdo original mantido abaixo; só foram adicionadas as regras e a nota de aplicação. Os scripts `hookscore.py` e `beats.py` e o arquivo `hooks.json` NÃO foram copiados: só o método em texto, com as 26 fórmulas transcritas no apêndice (decisão do Douglas, 2026-12-07: "não instala, usa só o método").

## Regras do Douglas (sempre acima desta skill)

- Douglas Gonçalves de Paula é pedagogo UNESP, neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e Família da Diocese de Franca (que presta serviço ao município de Franca) até 15/12/2026. Ele é **apoio pedagógico para os colegas professores**; para as famílias, é um profissional que busca atender o filho da melhor forma possível. **Nunca** posicionar como voltado a "educadores e pais" em pé de igualdade.
- Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sem neon, sem vermelho vivo, alto contraste, sempre cor + ícone + texto.
- CTA único: "Comenta CHECKLIST". Nada é publicado ou agendado sem aprovação do Douglas.
- Reels sem o Douglas aparecer: texto animado + ícones na tela, ou narração por voz de IA (1 por semana).
- Nunca inventar casos, dados, números, leis ou resultados. Verificar a norma exata antes de escrever sobre legislação. Não usar imagem nem dados de alunos.
- Monitorar é ler conteúdo público — nunca seguir, curtir, comentar, mandar mensagem ou acessar nada privado.

## Nota de aplicação (Douglas)

- **Limitação honesta do autor, registrada aqui para ninguém tratar o escore como previsão de viralização:** o hook scorer pega ganchos ruins (AUC 0,83 contra 10 ganchos deliberadamente ruins; 9 dos 10 abaixo da mediana do corpus real), mas **NÃO escolhe vencedores** — separar os acertos dos erros do mesmo criador deu **AUC 0,56, onde 0,50 é cara ou coroa**. Dos 5 checks, só SPECIFICITY separou as faixas (60 pontos de mediana); STAKES e ADDRESS tiveram medianas idênticas. Uso honesto: matar os ganchos obviamente fracos antes de gravar e confiar no gráfico de retenção depois. Corpus do teste: 74 ganchos reais de YouTube Shorts (o Instagram não entrega view counts sem login), views de 931 a 550.000.
- **Sem os scripts, o escore vira método manual:** avaliar cada gancho nos 5 checks — SPECIFICITY (números, nomes, marcadores concretos), STAKES (o que está em jogo), ADDRESS (fala com quem, especificamente), FRONTLOAD (a informação concreta vem nos primeiros 2 segundos?) e o check de dealbreaker (saudação, "stop scrolling", preâmbulo). Gancho abaixo de 50 não é gancho ainda. O beat sheet vira tabela manual: gancho ≤ 3 s, nenhum bloco acima de 4 s, nenhum trecho sem nada concreto, última linha ecoando uma palavra do gancho (loop).
- **Exemplos originais são do nicho do autor (freelance, contratos, agências):** "I lost $18,000 because of one missing contract" NÃO se aplica ao Douglas. Adaptar cada fórmula ao nicho dele com números e casos reais dele — ex.: Portaria MEC 421/2026, os 7 passos do checklist, "o mesmo jogo, três caminhos" — e, se faltar um número real, deixar `{{your number}}` e perguntar, nunca inventar.
- **Voz:** todo roteiro passa pelo perfil de voz em `voice-douglas.md` (nesta pasta) antes de ser mostrado. A voz do Douglas está lá, com frases reais dos pacotes das semanas 07/12 e 14/12.
- **Exemplos do Douglas no apêndice (07/12/2026):** cada uma das 26 fórmulas ganhou uma linha "Ex. Douglas:" com material real e verificado dele (pacotes 07/12 e 14/12, `voice-douglas.md`); onde falta um número, uma fala ou um caso real, o exemplo é `{{...}}` com a instrução de perguntar a ele — nunca inventado.
- **Zona segura de texto na tela:** nada acima de y=230 nem abaixo de y=1440 num quadro 1080x1920, e 230 px livres à direita (o autor usa y=230/y=1440 e 230 px; o art-director do projeto usa topo 250 px, base 380 px e direita 140 px — usar o mais conservador dos dois quando houver conflito).
- Integrada ao repositório em `docs/ig-reel.md` e ao template `templates/reel.md` (campo "Fórmula do gancho (nº)").

---

# ig-reel

Turns one raw idea into a Reel that somebody finishes.

Two tools live in this folder and they both actually run. Use them. Do not eyeball the hook and do not guess at the length.

> **Nota (Douglas):** os scripts `hookscore.py` e `beats.py` não foram instalados neste projeto (decisão dele: só o método, em texto). Aplicar o método à mão, como descrito na Nota de aplicação acima.

```bash
python3 hookscore.py hooks.txt              # rank your hook options
python3 hookscore.py --hook "one line"      # score a single one
python3 beats.py script.txt --target 30     # timed beat sheet before you shoot
```

## Before you write

1. Read `~/.claude/instagram/voice.md` if it exists. That is the user's voice profile: how they talk on camera, what they never say, who they are talking to. If it does not exist, ask for **three of their own reels**, transcribe or read them, infer the voice, and write the file. A script in the wrong voice is unusable, because they have to say it out loud.
   > **Nota (Douglas):** aqui o arquivo é `voice-douglas.md`, nesta pasta.
2. Read `hooks.json` in this folder. 26 formulas, each with a template, a filled example, the on-screen version, what it is for, and how it gets ruined. Four of them are in there because they kept turning up in real hooks, not because they completed a pattern.
   > **Nota (Douglas):** o `hooks.json` não foi copiado; as 26 fórmulas estão transcritas no apêndice desta skill.
3. If the idea is thin, do not pad it. Ask one batched question: what happened, to whom, and what did it cost or return. A Reel needs one specific true thing. Get it before writing.
4. If `~/.claude/instagram/swipe.md` exists, read it. `/ig-viral` writes that file, and it is the user's own evidence about which formulas are working in their niche right now. It beats the defaults in this file.

## The shape

A Reel is decided in the first two seconds and kept by the next five.

```
0:00 - 0:02   HOOK        the claim. Spoken line and on-screen line, written
                          separately. Motion in the first frame, not a static face.
0:02 - 0:07   THE STAKE   why this matters to the person watching. One line.
0:07 - ...    THE BODY    one idea per beat, and the frame changes every beat.
LAST 3s       THE PAYOFF  deliver what the hook promised, then the single ask.
LAST LINE     THE LOOP    echo one word from the hook so the replay lands clean.
```

Length: 15 to 45 seconds is the working range. Reels run to 3 minutes and almost nobody should use it. Under 7 seconds the loop counts inflate and nothing else does.
> **Nota (Douglas):** no projeto dele o padrão é 15–30 s (ideal); 7–15 s para dica rápida com loop; 30–90 s só para tutorial. Os vídeos gerados da semana 14/12 ficaram em 10 s e foram aprovados como estão.

## The loop

**1. Pick three hooks, not one.** Run the idea through `hooks.json`, choose three formulas that genuinely fit it, and write the spoken line plus the on-screen line for each. Different formulas, not three rewrites of one.

**2. Score them.** Put the three spoken lines in a file, one per line, and run `hookscore.py`. Show the user the ranking. If the top one is under 50, you do not have the hook yet and no amount of editing fixes that.

**3. Write the script** on the winning hook. Plain spoken language, the way the user actually talks. Contractions. Short lines. No sentence they would have to rehearse.

**4. Time it.** Run `beats.py script.txt --target {length}`. Fix every flag: a hook past 3 seconds, any beat over 4 seconds, a run of beats with nothing concrete in them, no loop. Re-run until it is clean.

**5. Humanize it.** Run the script through `/ig-human` before showing it. A written-sounding line is obvious the moment someone says it out loud.

**6. Print the block.** The script in a fenced block, the on-screen text as a separate list with timings, and then:

```
REEL READY
hook:       #3 Nobody Tells You, scored 86 STRONG
length:     28.4s across 9 beats at 165 wpm
on-screen:  6 cards
humanizer:  4 artefacts stripped, human score 81 PASS
caption:    run /ig-caption next
Reply "yes" to log it, or tell me what to change.
```

**7. Never publish.** This skill produces a script. The user shoots it and posts it. On "yes", append to `~/.claude/instagram/log.md` with the date, the hook formula used and the first line, so `/ig-audit` has a history later.
> **Nota (Douglas):** aqui nada é publicado nem agendado sem aprovação dele no chat; o log vive nos arquivos do pacote semanal.

## On-screen text is a separate script

Write it separately, every time. It is read before it is heard.

- **Six words or fewer per card.** It is being read at arm's length by someone who is not listening yet.
- **The hook card is up at frame 1**, not after a beat of silence.
- **Keep it inside the safe zone.** On a 1080x1920 frame, nothing above y=230 or below y=1440, and keep the right 230 pixels clear. The interface sits on top of everything outside that box: the caption, the action rail, the audio strip.
- **Never put the hook where the caption sits.** That is the bottom of the frame and it is covered.
- **Burn in captions for the body.** Most people watch muted first.

## Rules that make the difference

- **One idea per Reel.** If the script has two, you have two Reels. Say so.
- **Numbers over adjectives.** "$4,200" beats "a lot". If the user has not given a number, ask for one rather than writing around the hole.
- **Cut the intro.** No greeting, no "in this video", no name, no logo sting. The video starts at the sentence you would normally reach at second six.
- **Change the frame every beat.** A static shot for 8 seconds is where people leave, and `beats.py` will flag it.
- **One ask at the end.** Comment a keyword, save it, or follow. One.
- **Never fabricate.** No invented metrics, clients, revenue or outcomes under the user's name, even as a placeholder. If a number is needed and unknown, leave `{{your number}}` in the script and flag it.
- **Do not write a script around a trending audio the user cannot use.** If the idea needs the user's own voice, say so.

## Example

```
/ig-reel we cut proposal time from 5 hours to 20 minutes with one template
```

```
HOOKS  (scored)
  86  STRONG  #5  Time Collapse   "Proposals used to take me five hours. Twenty minutes now."
                                  on screen: 5 HOURS -> 20 MIN
  71  STRONG  #1  Cost Confession "I billed four hours a week for formatting. For two years."
                                  on screen: 2 YEARS WASTED
  54  OK      #9  The Steal       "Steal the proposal template that did it."
                                  on screen: STEAL THIS

Shooting #5: the ratio is believable, it reads in one glance on screen,
and the number is yours.
```

---

## Apêndice — as 26 fórmulas de gancho (transcritas de `hooks.json`)

Um Reel tem dois ganchos ao mesmo tempo, e não são a mesma frase: a primeira coisa que se diz e a primeira coisa na tela. O gancho falado tem cerca de 2 segundos; o da tela, cerca de 1, porque é lido antes de ser ouvido.

Regras gerais do arquivo original: escrever a linha falada e a linha da tela separadamente (na tela, a mais curta e direta, 6 palavras ou menos, sem pontuação desnecessária); sem preparação — o vídeo começa na frase que normalmente chegaria no segundo 6; dizer o número ("a lot" não é número); o primeiro quadro também é gancho (um rosto parado falando aos 0:00, sem movimento e sem texto, desperdiça três ganchos); se o gancho serviria para qualquer outra pessoa do nicho, não é o seu gancho — colocar ali o que só você pode dizer; um gancho promete algo — entregar antes da metade ou a retenção comprada é devolvida.

1. **Cost Confession** — Template: "{Specific amount} is what {one mistake} cost me." Ex.: "$18,000 is what one missing clause cost me." Tela: "$18,000 MISTAKE". Para: confiança, rápido — as pessoas terminam os vídeos em que você é quem fica mal. Armadilha: um custo falso ("it cost me my peace of mind" não é número e todo mundo percebe). Ex. Douglas: {{seu número}} — perguntar a ele antes de escrever.
2. **Negative Command** — Template: "Stop {common action}. Do {alternative} instead." Ex.: "Stop posting three times a day. Post twice and reply to every comment for an hour." Tela: "STOP POSTING DAILY". Para: salvamentos e discussão; o imperativo chama atenção que uma afirmação não chama. Armadilha: mandar parar algo que ninguém faz — o hábito tem que ser um que o espectador reconheça em si. Ex. Douglas: "Adaptar só na hora da prova? A adaptação começa no planejamento da aula."
3. **Nobody Tells You** — Template: "Nobody tells you that {uncomfortable truth about the thing they want}." Ex.: "Nobody tells you that your first 30 reels are supposed to flop." Tela: "YOUR FIRST 30 WILL FLOP". Para: público novo; posiciona você como quem diz a parte que ninguém diz. Armadilha: escolher uma verdade que todo mundo já diz. Ex. Douglas: "Ninguém te conta que o PEI não precisa esperar o laudo — a Portaria 421/2026 diz que o apoio começa pelo estudo de caso."
4. **The Replacement** — Template: "{This thing} replaced {expensive thing} for {price}." Ex.: "This $12 tool replaced the editor I was paying $2,000 a month." Tela: "$2,000 -> $12". Para: demos e vídeos de ferramenta; a diferença de preço faz o trabalho. Armadilha: exagerar a substituição — se substituiu 60% do trabalho, dizer 60%. Ex. Douglas: {{seu número}} — perguntar a ele antes de escrever.
5. **Time Collapse** — Template: "This used to take me {long time}. It now takes {short time}." Ex.: "Proposals used to take me five hours. They take twenty minutes now." Tela: "5 HOURS -> 20 MIN". Para: vídeos de processo em que o ganho é velocidade; lê-se num relance na tela. Armadilha: uma proporção em que ninguém acredita. Ex. Douglas: {{seu número}} — perguntar a ele antes de escrever.
6. **The Receipt** — Template: "I {did thing} for {N days}. Here are the actual numbers." Ex.: "I posted one reel a day for 60 days. Here is what it did to my DMs." Tela: "60 DAYS. REAL NUMBERS." Para: experimentos; combina com gravação de tela do painel real, que é todo o valor. Armadilha: não mostrar a tela — um vídeo de números sem tela é uma alegação de números. Ex. Douglas: {{seu número}} — perguntar a ele antes de escrever.
7. **Wrong Way, Right Way** — Template: "You are doing {thing} wrong, and it is not your fault. {The fix}." Ex.: "You are writing captions wrong, and it is not your fault. Instagram hides everything after line one." Tela: "YOUR CAPTIONS ARE CUT". Para: ensinar; o "não é sua culpa" impede que soe como insulto. Armadilha: pular a absolvição — "você está fazendo errado" sozinho faz as pessoas irem embora. Ex. Douglas: "Você está adaptando errado — e não é sua culpa. Adaptar não é deixar mais fácil: é mudar o como sem tirar o desafio."
8. **Insider Leak** — Template: "I spent {N years} {inside the thing}. Here is what we never said out loud." Ex.: "I spent six years selling agency retainers. Here is what we never put in the proposal." Tela: "6 YEARS INSIDE". Para: autoridade sem slide de credencial; só funciona se os anos forem reais. Armadilha: prometer um segredo e entregar o folheto. Ex. Douglas: "Acompanho crianças com deficiência na escola desde 2022. Aqui está o que a sala de aula nunca diz em voz alta."
9. **The Steal** — Template: "Steal this {artifact}. It took me {time} to get right." Ex.: "Steal this four-line follow-up. It took me two years and a lot of dead leads." Tela: "STEAL THIS". Para: salvamentos e envios, as duas métricas que mais movem o alcance. Armadilha: o artefato não estar na tela — se não dá para printar, não há nada para roubar. Ex. Douglas: "Roube este mapa da adaptação em 1 página — e o checklist de 7 passos." Tela: "MAPA DA ADAPTAÇÃO".
10. **If This, Then Watch** — Template: "If you {specific situation}, this {short time} fixes it." Ex.: "If your reels get views and no followers, the next 40 seconds fix it." Tela: "VIEWS BUT NO FOLLOWERS?" Para: qualificar forte — menos gente fica, e quem fica é quem compra. Armadilha: uma situação tão ampla que não qualifica ninguém. Ex. Douglas: "Se o seu aluno está esperando o laudo para ter apoio, estes segundos resolvem: ele não precisa esperar."
11. **Numbered With A Favourite** — Template: "{N} {things} that {outcome}. Number {k} is the one nobody uses." Ex.: "Five caption edits that double saves. Number four is the one nobody does." Tela: "5 EDITS. #4 IS THE ONE." Para: retenção no meio — nomear um favorito dá motivo para ficar depois dos 3 segundos. Armadilha: N acima de 7. Ex. Douglas: "5 sinais de que uma criança precisa de apoio pedagógico. O sinal 5 é o que o professor sente primeiro: 'Você sente que ela precisa de algo a mais. Confie nisso.'"
12. **The Objection** — Template: "\"{Objection they actually say}.\" Fine. Here is the version that works anyway." Ex.: "\"I don't want to be on camera.\" Fine. Here is the faceless version that still sells." Tela: "\"I HATE BEING ON CAMERA\"". Para: vender para quem já disse não uma vez. Armadilha: inventar a objeção — tirar literalmente de um DM ou comentário, com a gramática ruim e tudo. Ex. Douglas: {{objeção real de um DM ou comentário}} — tirar literalmente de um comentário, sem inventar.
13. **Before And After, On Screen** — Template: "{Show the old thing}. {Show the new thing}. {One sentence on the lever}." Ex.: "This was my profile in March. This is it now. I changed the name field, nothing else." Tela: "MARCH / NOW". Para: qualquer coisa visual — o corte entre os dois quadros é o gancho, as palavras são secundárias. Armadilha: três alavancas — nomear uma única coisa que mudou. Ex. Douglas: "A mesma atividade de matemática: material concreto, desenho ou cálculo mental. O objetivo é o mesmo."
14. **The Callout** — Template: "{Specific group}, this is the one you have been ignoring." Ex.: "Photographers charging under $2,000: this is the pricing page you have been avoiding." Tela: "PHOTOGRAPHERS UNDER $2K". Para: cortar um público amplo até o que converte; a taxa de envio sobe porque as pessoas marcam umas às outras. Armadilha: um grupo tão grande que não é um chamado — "empreendedores" não é um grupo. Ex. Douglas: "Professor, você adapta a atividade ou só facilita demais?"
15. **The Flop Record** — Template: "My first {N} {attempts} did nothing. Here is what changed on {N+1}." Ex.: "My first 47 reels averaged 300 views. Number 48 did 400,000. One thing was different." Tela: "47 FLOPS, THEN THIS". Para: quem está no começo, que é a maior parte do público; alta taxa de comentários. Armadilha: fazer a mudança soar como sorte — se a resposta for "tive sorte", não há vídeo. Ex. Douglas: {{seu número}} — perguntar a ele antes de escrever.
16. **The Verbatim Question** — Template: "\"{Question exactly as it was asked}\" - I get this every week." Ex.: "\"How do I post consistently without hating it?\" I get this one every week." Tela: "ASKED EVERY WEEK". Para: busca — uma pergunta digitada como as pessoas digitam é o que a busca do Instagram casa. Armadilha: arrumar a pergunta — o valor está nas palavras delas, erros de digitação e tudo. Ex. Douglas: {{pergunta real que chega toda semana}} — tirar literalmente de um comentário ou DM, sem arrumar.
17. **Head To Head** — Template: "{A} versus {B}. I ran both for {time} and one of them was not close." Ex.: "Carousels versus reels. I ran both for 90 days and it was not close." Tela: "CAROUSELS vs REELS". Para: comentários — as pessoas chegam já com uma opinião, que é o ponto. Armadilha: recusar-se a escolher — uma comparação com final diplomático é um vídeo sem final. Ex. Douglas: {{sua comparação, com os dois lados testados de verdade}} — sem teste real, não usar esta fórmula.
18. **Cold Open Demo** — Template: "{Start mid-action, already doing the thing.} Watch what this does." Ex.: "Watch what happens when I paste a competitor's caption into this." Tela: "WATCH THIS". Para: gravações de tela e qualquer coisa com resultado visível; nenhuma preparação, a mão já está se movendo. Armadilha: um resultado que leva 12 segundos para chegar — se o payoff é lento, cortar para ele e mostrar a espera depois. Ex. Douglas: "Veja o que acontece quando a mesma atividade chega em três caminhos."
19. **The Deadline** — Template: "{Thing} changes on {date}. Do {action} before then." Ex.: "Your top nine grid crops change the second you post a reel. Fix the covers first." Tela: "BEFORE YOU POST AGAIN". Para: urgência real — mudanças de plataforma, janelas sazonais, atualizações de política. Armadilha: urgência fabricada — um prazo falso e todos os próximos são descontados. Ex. Douglas: {{prazo real, com data e fonte verificadas}} — sem prazo real, não usar esta fórmula.
20. **Permission** — Template: "You do not need {the thing everyone says you need}." Ex.: "You do not need a niche. You need one person you can name." Tela: "YOU DON'T NEED A NICHE". Para: alívio; taxa de salvamento muito alta, porque remove um bloqueio em vez de somar uma tarefa. Armadilha: remover o bloqueio sem colocar nada no lugar — a segunda metade é o vídeo inteiro. Ex. Douglas: "Você não precisa de laudo para começar o apoio."
21. **Mid-Sentence Start** — Template: "{...and that is when {the turn}.}" Ex.: "...and that is when the client asked for the money back. Three days after approving it." Tela: "HE ASKED FOR A REFUND". Para: histórias — começar no meio da cena faz o espectador sentir que chegou atrasado, o que é motivo para ficar. Armadilha: nunca voltar para preencher a lacuna — entregar o contexto até o segundo 8 ou parece erro. Ex. Douglas: "...e quando o caminho chega na criança, ela joga junto."
22. **Contrarian Flip** — Template: "{Well-known saying, inverted.}" Ex.: "Nice guys finish first." Tela: "NICE GUYS FINISH FIRST". Para: comentários — o espectador precisa parar e conferir se ouviu errado. Armadilha: inverter um ditado que ninguém diz — o original precisa ser um reflexo. Ex. Douglas: "Adaptar é facilitar? Não. Adaptar é mudar o como sem tirar o desafio."
23. **The Statistic** — Template: "{N}% of {group} {surprising fact}." Ex.: "33% of high school graduates never read another book." Tela: "33% NEVER READ AGAIN". Para: envios — um número que a pessoa pode repetir no jantar é enviado para alguém. Armadilha: uma estatística sem fonte — dizer de onde veio no vídeo ou não usar. **Regra do Douglas: estatística sem fonte verificada não entra.** Ex. Douglas: "O registro leva 48 segundos — testado por 10 profissionais durante 7 dias."
24. **The Reveal** — Template: "This is the new {thing}." Ex.: "This is the new Sony point and shoot, and it fixes the one thing I hated." Tela: "THE NEW ONE". Para: qualquer coisa física ou visual — o objeto é o gancho e as palavras são legendas dele. Armadilha: segurar o objeto sem dizer o que ele muda — um reveal sem aposta é um anúncio. Ex. Douglas: "Este é o mapa da adaptação em 1 página."
25. **Someone Else's Result** — Template: "There was one {person} who {outcome} in {time}." Ex.: "There was one creator who grew a million subscribers in a single month." Tela: "1M SUBS IN ONE MONTH". Para: prova quando o usuário ainda não tem o próprio número; terceira pessoa é permitida se for verdade. Armadilha: sem nome e sem link — um milagre anônimo é um boato. Ex. Douglas: {{nome e resultado reais, com fonte}} — sem nome e sem fonte, não usar.
26. **The Superlative** — Template: "The {fastest / biggest / only} {thing} is {the answer}." Ex.: "The fastest way to get confident is to build evidence you cannot argue with." Tela: "THE FASTEST WAY". Para: vídeos de uma única afirmação, sem história; é a forma mais comum na natureza e a mais fácil de escrever mal. Armadilha: um superlativo com resposta mole — se a segunda metade for "consistência", você não disse nada. Ex. Douglas: "A única coisa que decide o apoio é o estudo de caso — feito pela escola, com a família."
