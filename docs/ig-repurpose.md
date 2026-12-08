> Fonte original: https://github.com/Jakeschincariol/instagram-agent-skill — skills/ig-repurpose/SKILL.md — conteúdo original mantido abaixo; só foram adicionadas as regras e a nota de aplicação.

## Regras do Douglas (sempre acima desta skill)

- Douglas Gonçalves de Paula é pedagogo UNESP, neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e Família da Diocese de Franca (que presta serviço ao município de Franca) até 15/12/2026. Ele é **apoio pedagógico para os colegas professores**; para as famílias, é um profissional que busca atender o filho da melhor forma possível. **Nunca** posicionar como voltado a "educadores e pais" em pé de igualdade.
- Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sem neon, sem vermelho vivo, alto contraste, sempre cor + ícone + texto.
- CTA único: "Comenta CHECKLIST". Nada é publicado ou agendado sem aprovação do Douglas.
- Nunca inventar casos, dados, números, leis ou resultados. Verificar a norma exata antes de escrever sobre legislação. Não usar imagem nem dados de alunos.

## Nota de aplicação (Douglas)

- **O que esta skill acrescenta:** extrair, não resumir — de um material longo do Douglas, tirar o que fica em pé sozinho (afirmações que começariam uma discussão, números, histórias com pessoa/cena/custo, mecanismos do tipo "o jeito que isso realmente funciona é...", erros admitidos e frases já citáveis) e listar o que foi achado, com contagens, antes de escrever qualquer coisa. Se o material render menos de 4 itens, ele é fino — e 4 posts espremidos dele serão finos também; dizer isso.
- **Fontes longas do Douglas:** os roteiros de narração dos Reels narrados (Podcast AI Studio), a página "Comece por aqui" (checklist de 7 passos), os textos dos carrosséis e, no futuro, uma live ou palestra dele. Cada extração vira 1 post e cada post fica em pé sozinho — o espectador não viu a fonte e nunca vai ver; nunca escrever "como eu disse no meu último vídeo".
- **Formato por extração:** afirmação, erro e história vão para Reel (precisam de voz e rosto — adaptar: no caso dele, voz de narração + texto na tela, sem ele aparecer); mecanismo e lista numerada vão para carrossel (precisam ser relidos); frase citável vai para story, não para post.
- **Variar a fórmula do gancho** (uma por extração, do `hooks.json` transcrito no `/ig-reel`): 5 posts de uma fonte com a mesma forma de gancho soam como fábrica de conteúdo, porque é isso mesmo.
- **Ordem na semana:** a afirmação mais forte primeiro, a história no meio da semana, o mecanismo por último, quando quem gostou dos anteriores está esperando.
- **Rascunhar 1 por vez, quando pedirem:** cada um passa pelo `/ig-reel` e pelo `/ig-human`. Não despejar 4 roteiros prontos de uma vez — todos vão soar iguais e o usuário não vai gravar nenhum.
- Integrada ao repositório em `docs/ig-repurpose.md`.

---

# ig-repurpose

One good long asset contains four to six posts. Most people extract one and throw the rest away.

## Input

A transcript, an article, a newsletter, a script, a call summary, a livestream. If the user gives a URL and this session has a transcript tool, use it; otherwise ask them to paste. Read the whole thing before extracting anything.

If the source is a video the user owns, ask for the file too. A Reel built on their own footage beats one built on their own words read again.

## Extract, do not summarise

A summary of a video is not a Reel. Nobody wants the summary. Go through the asset and pull out the things that stand alone:

| pull | what it is |
| --- | --- |
| **Claims** | every sentence that would start an argument |
| **Numbers** | every figure, cost, duration, percentage |
| **Stories** | every moment with a person, a scene and a cost |
| **Mechanisms** | every "the way this actually works is..." |
| **Mistakes** | every admission of something that went wrong |
| **Lines** | every sentence already quotable as-is |

List what you found, with counts, before writing anything. If the asset yields fewer than four items, it is thin, and four posts squeezed out of it will be thin too. Say that.

## Then pick the format per extract

Not everything is a Reel.

- **Claim, mistake, story** to a Reel. They need a voice and a face.
- **Mechanism, numbered list** to a carousel. They need to be re-read.
- **A quotable line** to a story frame, not a post.

## Then build the week

Each extract becomes one post and each post stands completely on its own. The viewer has not seen the source and never will. Never write "as I said in my latest video". The post is the thing.

Assign a hook formula from `ig-reel/hooks.json` to each and vary them. Five posts from one source with the same hook shape reads as a content mill, because it is one.

If the source is the user's own video, **use the actual footage**. The clip where they said the thing, with the real reaction in it, beats a re-record every time. Cut on the sentence, not on the breath.

Order across the week so the strongest claim goes first, the story lands midweek, and the mechanism goes last, when the people who liked the earlier ones are watching for it.

## Output

```
SOURCE: "Why we killed discovery calls" (42 min podcast, 8,900 words)

FOUND  5 claims, 9 numbers, 3 stories, 4 mechanisms, 2 mistakes, 7 quotable lines

WEEK
TUE  REEL      #2  Negative Command  Stop running discovery calls
                                     use the 14:20 clip, he laughs at the end
WED  CAROUSEL  Job B caption         The 4-question form that replaced the call
FRI  REEL      #21 Mid-Sentence      "...and he asked for a refund nine days later"
SUN  REEL      #5  Time Collapse     Six hours a week back, one deleted link

Say "write Tuesday" and I will draft it.
```

Then draft on request, one at a time, each through `/ig-reel` and `/ig-human`. Do not dump four finished scripts at once. They will all sound the same and the user will shoot none of them.
