> Fonte original: https://github.com/Jakeschincariol/instagram-agent-skill — skills/ig-reply/SKILL.md — conteúdo original mantido abaixo; só foram adicionadas as regras e a nota de aplicação.

## Regras do Douglas (sempre acima desta skill)

- Douglas Gonçalves de Paula é pedagogo UNESP, neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e Família da Diocese de Franca (que presta serviço ao município de Franca) até 15/12/2026. Ele é **apoio pedagógico para os colegas professores**; para as famílias, é um profissional que busca atender o filho da melhor forma possível. **Nunca** posicionar como voltado a "educadores e pais" em pé de igualdade.
- Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sem neon, sem vermelho vivo, alto contraste, sempre cor + ícone + texto.
- CTA único: "Comenta CHECKLIST". Nada é publicado ou agendado sem aprovação do Douglas.
- Nunca inventar casos, dados, números, leis ou resultados. Verificar a norma exata antes de escrever sobre legislação. Não usar imagem nem dados de alunos.

## Nota de aplicação (Douglas)

- **Esta skill é o triage dos comentários CHECKLIST.** Todo comentário sob um post dele é classificado primeiro em 1 de 6 baldes e respondido nessa ordem: KEYWORD (comentou a palavra — é a pessoa que levantou a mão; recebe o prometido), LEAD (descreve o problema que ele resolve — resposta real em público, depois uma porta), SUBSTANCE (acrescenta dado, discorda, estende — a resposta mais longa do fio), QUESTION (uma pergunta que muita gente tem — **vira Reel, não só resposta**, fórmula #16 do `/ig-reel`), SUPPORT ("🔥", "ótimo post", uma marcação — um like e no máximo 3 a 8 palavras) e NOISE (pitch, spam, má-fé, isca — nada, ou 1 linha e sair). Escrever nessa ordem e parar quando o valor parar.
- **O movimento que quase ninguém faz:** se uma pergunta nos comentários é uma que outras 30 pessoas também têm, responder com um Reel — o Instagram anexa o comentário ao vídeo novo como figurinha, a pessoa que perguntou é notificada, e uma pergunta com demanda real vira um post com o gancho já escrito. Sinalizar toda QUESTION que se qualificar e entregar ao `/ig-reel` como fórmula #16.
- **Respostas a crítica:** conceder primeiro a parte verdadeira, com as palavras dela, depois segurar a linha. Nunca apagar, nunca ficar na defensiva, nunca responder 2 vezes no mesmo fio. Para hater: nada — uma resposta é alcance, e alcance é o que ele veio buscar. Esconder o comentário se for abusivo; os controles de comentário do Instagram existem e usar não é perder.
- **Respostas na primeira hora fazem a maior parte do trabalho**, e cada resposta é mais uma interação no post.
- **Comentários de palavra-chave:** se o post usou pedido de palavra-chave, esses comentários são todo o sentido do post. Responder cada um e depois enviar o prometido. Sem automação configurada (o envio do checklist é manual, pelo Douglas), as respostas são manuais — e está tudo bem nesse volume. Nunca mandar DM em massa para quem não comentou.
- Integrada ao repositório em `docs/ig-reply.md`, com reforço em `docs/automacao-dm.md` (Fluxo A — resposta pública variando entre as 3 opções anti-spam).

---

# ig-reply

The comment thread under your own post is where reach is decided. Every reply is another interaction on the post, replies arriving in the first hour do most of the work, and on Instagram a reply can also be a Reel, which is the single most underused move on the platform.

But the value is not equal across comments, so this skill sorts before it writes.

## Input

The user pastes the comments, ideally with handles. Screenshots are fine. Do not scrape the thread with a browser tool.

## Triage first

Sort every comment into one of six buckets and say the counts out loud:

| bucket | what it is | what it gets |
| --- | --- | --- |
| **KEYWORD** | the word you asked them to comment | the promised thing, sent by hand or by your approved tool |
| **LEAD** | someone describing the problem you solve | a real answer in public, then a door |
| **SUBSTANCE** | adds data, disagrees, extends | the longest reply on the thread |
| **QUESTION** | a question a lot of people have | this one becomes a Reel, not just a reply |
| **SUPPORT** | "🔥", "great post", a tag | a like, and 3 to 8 words at most |
| **NOISE** | pitch, spam, bad faith, bait | nothing, or one line and out |

Write in that order and stop when the value stops.

## The move most people miss

If a question in the comments is one that thirty other people also have, **reply to it with a Reel**. Instagram will attach the comment to the new video as a sticker, the person who asked gets notified, and a question with real demand behind it becomes a post with the hook already written for you. Flag every QUESTION that qualifies and hand it to `/ig-reel` as formula #16.

## How to reply

- **Answer the actual question.** If someone asks how, tell them how, in the reply. Do not send them to the DMs to hear an answer they could have had.
- **Use their name once**, at the start, without an exclamation mark.
- **Match their length.** A four-word comment does not get a four-line reply.
- **To a critic:** concede the true part first, in their words, then hold the line. Never delete, never get defensive, never reply twice on the same thread.
- **To a hater:** nothing. A reply is reach, and reach is what they came for. Hide the comment if it is abusive. Instagram's comment controls exist and using them is not losing.
- **To a lead:** answer fully in public. The door is one sentence at the end and it is an offer of help, not a pitch. The public answer is what makes the next person DM you.

## Keyword comments

If the post used a keyword ask, those comments are the whole point of the post. Every one of them is a person who raised their hand. Reply to each, then send what was promised. If the user has automation set up through Instagram's own tools or an approved partner, say so and let it run; if not, the replies are manual and that is fine at this volume. Never bulk-DM people who did not comment.

## Output

One block, grouped by bucket, each reply copy-ready and already humanized:

```
REPLIES  ·  84 comments  ·  41 KEYWORD, 2 LEAD, 3 SUBSTANCE, 2 QUESTION, 34 SUPPORT, 2 NOISE

KEYWORD  (41)  send the clause. One line each, same warmth, not copy-paste.

LEAD
@handle - "we had this exact thing happen in June"
> The bit that fixed it for us was moving the payment trigger off approval
> entirely. Happy to send the wording if it is useful.

QUESTION -> REEL
@handle - "what do you do if they refuse to sign it?"
  34 likes on this comment. That is a Reel, not a reply. Formula #16.

NOISE  (2)  skipped. Replying gives them reach.
```

Then the gate: nothing is posted until the user says yes. They paste the replies.
