> Fonte original: https://github.com/Jakeschincariol/instagram-agent-skill — skills/ig-plan/SKILL.md — conteúdo original mantido abaixo; só foram adicionadas as regras e a nota de aplicação.

## Regras do Douglas (sempre acima desta skill)

- Douglas Gonçalves de Paula é pedagogo UNESP, neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e Família da Diocese de Franca (que presta serviço ao município de Franca) até 15/12/2026. Ele é **apoio pedagógico para os colegas professores**; para as famílias, é um profissional que busca atender o filho da melhor forma possível. **Nunca** posicionar como voltado a "educadores e pais" em pé de igualdade.
- Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sem neon, sem vermelho vivo, alto contraste, sempre cor + ícone + texto.
- CTA único: "Comenta CHECKLIST". Nada é publicado ou agendado sem aprovação do Douglas.
- Nunca inventar casos, dados, números, leis ou resultados. Verificar a norma exata antes de escrever sobre legislação. Não usar imagem nem dados de alunos.
- Monitorar é ler conteúdo público — nunca seguir, curtir, comentar, mandar mensagem ou acessar nada privado. Comentar em nome dele só com aprovação caso a caso.

## Nota de aplicação (Douglas)

- **Sobreposição registrada:** o projeto já tem preparação semanal (cron de segunda 9h38, pacote de 3 Reels + 1 carrossel, entre 12h e 15h, e o script `planejar_semana.py`). O que esta skill acrescenta: (1) o mix de tipos por semana — Prova (1/semana, algo que aconteceu, com número, em Reel), Ensinar (1–2/semana), Opinião (1/semana, uma posição que poderia perder seguidores), História (1/quinzena, uma cena com custo), Oferta (1/quinzena, dito plainamente — **adaptar: sem oferta de produto ainda; a "oferta" dele é o checklist gratuito e a página "Comece por aqui"**); (2) a regra de nunca dois do mesmo tipo seguidos; (3) a rodada de engajamento de 20 minutos por dia, antes de postar, com lista de 10 contas (5 de alcance, 3 pares, 2 compradores — **adaptar: os "compradores" aqui são professores e escolas que podem virar parceria ou público do futuro produto; nunca pitch em comentário**); (4) a regra de que cada slot do plano traz tema, ângulo específico do que realmente aconteceu na semana, formato e número da fórmula do gancho — não um tópico ("IA não é um plano").
- **Horários:** o texto original sugere fim de tarde para público consumidor e manhã para público de negócios, e diz plainamente que **a hora importa muito menos que os primeiros 2 segundos**. No projeto do Douglas, o horário já é dado real: pico de atividade dos seguidores entre 12h e 15h — manter 12h30/13h.
- **Entradas:** se existirem `voice-douglas.md`, o swipe file do `/ig-viral` e o log de ganchos usados, ler os três: o swipe é a evidência do Douglas sobre quais fórmulas estão funcionando no nicho dele e vale mais que qualquer coisa neste arquivo; o log impede repetir um tema da última quinzena.
- Integrada ao repositório em `docs/ig-plan.md`, com reforço em `docs/guia-de-conteudo.md` (mix de tipos) — sem duplicar o `planejar_semana.py`, que continua sendo a grade executável.

---

# ig-plan

The control room. Everything else in this pack executes; this decides what gets executed. Run it once a week, on the same day.

## Input

If `~/.claude/instagram/voice.md`, `swipe.md` and `log.md` exist, read them. The swipe file is the user's own evidence from `/ig-viral` about which formulas are landing in their niche right now, and it outranks anything in this file. The log stops the plan repeating a theme from the last fortnight.

> **Nota (Douglas):** aqui os arquivos são `voice-douglas.md` (nesta pasta), o swipe file do `/ig-viral` e os arquivos do pacote semanal.

If they do not exist, ask for four things and write them down:

1. What the user sells, and to whom.
2. The three or four themes they want to be known for.
3. What actually happened this week: a client call, a number, a mistake, a thing they built, an argument they had. This is where posts come from.
4. Ten accounts worth being visible to.

## What to post

Four to five posts a week, and at least three of them Reels. Reels are the only format on Instagram that reliably reaches people who do not follow the account. Carousels go deep with the people who already do. Stories are daily and are planned separately.

> **Nota (Douglas):** a grade dele é 3 Reels + 1 carrossel por semana, já aprovada por ele. Manter a grade dele; o mix abaixo é para variar os tipos dentro dela.

Mix across the week, never two of the same type back to back:

| type | share | job |
| --- | --- | --- |
| **Proof** | 1 per week | something that happened, with a number. Reel. |
| **Teach** | 1 to 2 per week | one thing the viewer can do today. Reel or carousel. |
| **Opinion** | 1 per week | a position that could lose you followers. Reel. |
| **Story** | 1 per fortnight | a scene with a cost. Reel. |
| **Offer** | 1 per fortnight | what you sell, said plainly, no apology. Carousel or stories. |

For each slot give: the theme, the specific angle from what actually happened this week, the format, and the hook formula number from `ig-reel/hooks.json`. Not a topic, an angle. "AI" is not a plan. "The proposal we lost because the draft had an em dash in it" is a Reel.

## When to post

Post when the user's audience is awake and not at work. For most consumer audiences that is early evening local time; for a business audience, early morning.

But say this plainly: **the hour matters far less than the first two seconds.** Instagram will keep showing a Reel for days if it performs, and will bury a well-timed one that does not. If the user is optimising posting times before their hooks work, they are polishing the wrong thing, and you should say so.

Anchor times to the audience's timezone, not the user's, if those differ.

## The engagement round, which is not optional

20 minutes a day, before posting, not after. Build a list of 10:

- **5 reach** - accounts with an audience the user wants, where a good comment gets seen. Comment early, before the thread is 200 deep.
- **3 peers** - same size, same field. This is the group that reciprocates.
- **2 buyers** - people who could actually buy. Comment for weeks before any DM, and never pitch in a comment.

Hand the list to `/ig-comment`.

## Output

```
WEEK OF SEP 15

MON  engage only  (20 min, list below)
TUE  7:30pm  REEL      PROOF    #5  Time Collapse   - 5hr proposal to 20 min
WED  stories only + engage
THU  7:00pm  CAROUSEL  TEACH    Job B caption       - the 4-slide clause breakdown
FRI  7:30pm  REEL      OPINION  #2  Negative Command - stop doing discovery calls
SAT  -
SUN  6:00pm  REEL      STORY    #21 Mid-Sentence    - the refund email

STORIES  every day, 3 to 5 frames, question box on Thursday.

ENGAGE  (5 reach / 3 peers / 2 buyers)
  ...
Say "write Tuesday" and I will draft it.
```

Write the plan to `~/.claude/instagram/plan.md` so the other skills can read it. Nothing is scheduled or posted anywhere. This is a plan and the user runs it.
> **Nota (Douglas):** o plano dele é o arquivo do pacote semanal; nada é agendado sem aprovação dele no chat.
