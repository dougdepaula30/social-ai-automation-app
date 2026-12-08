> Fonte original: https://github.com/Jakeschincariol/instagram-agent-skill — skills/ig-carousel/SKILL.md — conteúdo original mantido abaixo; só foram adicionadas as regras e a nota de aplicação.

## Regras do Douglas (sempre acima desta skill)

- Douglas Gonçalves de Paula é pedagogo UNESP, neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e Família da Diocese de Franca (que presta serviço ao município de Franca) até 15/12/2026. Ele é **apoio pedagógico para os colegas professores**; para as famílias, é um profissional que busca atender o filho da melhor forma possível. **Nunca** posicionar como voltado a "educadores e pais" em pé de igualdade.
- Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sem neon, sem vermelho vivo, alto contraste, sempre cor + ícone + texto.
- CTA único: "Comenta CHECKLIST". Nada é publicado ou agendado sem aprovação do Douglas.
- Nunca inventar casos, dados, números, leis ou resultados. Verificar a norma exata antes de escrever sobre legislação. Não usar imagem nem dados de alunos.

## Nota de aplicação (Douglas)

- **As artes são feitas no Canva** (pedido do Douglas em 2026-12-07), não em HTML impresso via Chrome headless como sugere o texto original. O método de copy continua valendo; a construção dos arquivos muda para o Canva, na paleta da inclusão e nas fontes Montserrat Bold + Inter.
- **O que esta skill acrescenta ao projeto:** o slide 2 como segunda capa (não pode ser preparação — o Instagram pode mostrar o carrossel de novo a partir de um slide posterior para quem não engajou da primeira vez); o slide de recap como o slide que as pessoas printam e enviam (o "mapa em 1 página" das semanas 07/12 e 14/12 já é esse slide — manter); o @ do perfil em todo slide, pequeno, no canto inferior (prints viajam sem o autor); e a regra de manter o texto da capa bem dentro do meio, longe dos 120 px externos de cada lado, porque o corte da grade muda.
- **Estrutura já usada no projeto:** 8 slides, 4:5 (1080x1350), slide 1 gancho, 1 ideia por slide, slide 7 mapa salvável, slide 8 CTA único. A legenda do carrossel é Job B do `/ig-caption` (a primeira linha é o gancho, porque a capa já gastou as 6 palavras).
- **Slide não é parágrafo:** no máximo 25 palavras de apoio por slide; manchete de 3 a 7 palavras. Se um slide precisa de parágrafo, são dois slides.
- Integrada ao repositório em `docs/ig-carousel.md`; o reforço desta skill foi aplicado ao template `templates/carrossel.md` (seção "Regras do ig-carousel", 07/12/2026).

---

# ig-carousel

Carousels are the highest-dwell format on the grid, because a swipe is an interaction and a scroll is not. They also get a second chance: Instagram can show a carousel again starting from a later slide to someone who did not engage the first time, so slide two has to stand on its own as well.

The format rewards one idea broken into steps. It punishes a caption cut into pieces.

## When to use it instead of a Reel

Use a carousel when the idea has **sequence and needs to be re-read**: steps, a framework with parts, a before and after, a list worth screenshotting. Use a Reel when the idea has motion, a face, or a payoff that has to be seen happening.

If the idea is one claim, it is neither. Hand it to `/ig-reel` and say so.

## Structure

6 to 10 slides. The cap is 20 and 20 is almost always a book nobody finishes. Under 5 and the swipe never starts.

```
1         COVER     the hook. 6 words or fewer, at a size that is legible in
                    the grid at thumbnail. One line of promise under it.
2         THE STAKE why this matters, in one sentence. This slide is also a
                    second cover, so it cannot be setup.
3 to N    ONE IDEA PER SLIDE. A headline of 3 to 7 words, at most 25 words
                    under it. If a slide needs a paragraph, it is two slides.
N+1       RECAP     the whole thing as a list. This is the screenshot slide.
LAST      CTA       one action. Save, comment a keyword, or follow. One.
```

## Slide copy rules

- **The cover is 80% of the result.** Six words. Big. Nothing on the deck saves a cover nobody swipes.
- **Design for the grid crop.** The profile grid crops to a portrait rectangle that is taller than it is wide, and the exact ratio has moved more than once. Build at 1080x1350 and keep the cover text well inside the middle, clear of the outer 120 pixels on every side, and the crop stops mattering.
- **Number the slides** (3/8). Completion goes up when people can see the end.
- **No slide is a paragraph.** If it cannot be said in 25 words, split it.
- **The recap slide is the one people screenshot and send.** Sends are the strongest signal you can earn. Make it standalone and readable with no context.
- **The handle on every slide**, small, bottom corner. Screenshots travel without you.
- **Alt text on the cover at minimum.** It is read by screen readers and by Instagram.

## Building the files

Instagram wants 1080x1350 (4:5), JPEG or PNG, up to 20 items. Build it as HTML and print each slide:

```bash
# one <section> per slide, 1080x1350, page-break-after: always
# then Chrome headless --print-to-pdf, or any HTML-to-image you already use
```

> **Nota (Douglas):** as artes são feitas no Canva, não em HTML. Ver a Nota de aplicação acima.

Write the HTML with `width:1080px; height:1350px`, a single accent colour, and type no smaller than 32px, because this is read on a phone at a third of its real size. If the project has a brand skill or a design system, use it and do not invent a palette.

## Output

The slide-by-slide copy first, as a numbered list the user can read in ten seconds and edit before anything is rendered. Then the **caption**, which for a carousel is Job B in `/ig-caption`: the caption is doing work here, because the cover has already used its six words.

Run both through `/ig-human`. Build the files only after the user approves the copy.

```
CARROSSEL · 8 slides — "3 erros ao adaptar uma atividade" (semana 07/12, carrossel real do Douglas)
1  COVER   "Você adapta a atividade ou só facilita demais?"
2  STAKE   "Adaptar não é deixar mais fácil. É mudar o como sem tirar o desafio."
3  ERRO 1  "Tirar o conteúdo em vez de mudar o caminho" → "Mantenha o objetivo, mude a forma de chegar lá."
4  ERRO 2  "Dar a mesma adaptação para todas as crianças" → "Adaptação é individual."
5  ERRO 3  "Adaptar só na hora da prova" → "A adaptação começa no planejamento da aula."
6  EXEMPLO "Mesma atividade de matemática: material concreto, desenho ou cálculo mental. O objetivo é o mesmo."
7  RECAP   "Mapa da adaptação em 1 página" (slide salvável — o que se printa e envia)
8  CTA     "Salva este mapa e comenta CHECKLIST"

Caption: Job B, primeira linha "adaptação curricular", 4 hashtags, Franca/SP.
```

Nothing is uploaded. The user posts it.
