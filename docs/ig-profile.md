> Fonte original: https://github.com/Jakeschincariol/instagram-agent-skill — skills/ig-profile/SKILL.md — conteúdo original mantido abaixo; só foram adicionadas as regras e a nota de aplicação. O arquivo `rubric.json` (rúbrica de 100 pontos) NÃO foi copiado: só o método em texto (decisão do Douglas, 2026-12-07: "não instala, usa só o método").

## Regras do Douglas (sempre acima desta skill)

- Douglas Gonçalves de Paula é pedagogo UNESP, neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e Família da Diocese de Franca (que presta serviço ao município de Franca) até 15/12/2026. Ele é **apoio pedagógico para os colegas professores**; para as famílias, é um profissional que busca atender o filho da melhor forma possível. **Nunca** posicionar como voltado a "educadores e pais" em pé de igualdade.
- Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sem neon, sem vermelho vivo, alto contraste, sempre cor + ícone + texto.
- CTA único: "Comenta CHECKLIST". Nada é publicado ou agendado sem aprovação do Douglas.
- Nunca inventar casos, dados, números, leis ou resultados. Verificar a norma exata antes de escrever sobre legislação. Não usar imagem nem dados de alunos.

## Nota de aplicação (Douglas)

- **Estado atual do perfil (dez/2026):** o nome já é "Douglas | Inclusão Escolar" (aprovado por ele e trocado no aplicativo); a bio já é "Pedagogo UNESP 🎓 | Neuropsicopedagogo / Inclusão escolar na prática 🧩 / Apoio pedagógico a professores | Franca/SP 👇"; 3 posts fixados (os carrosséis "Quem sou eu", "O que faz o apoio pedagógico?" e "7 passos para incluir de verdade"); 4 destaques (Sobre mim, Inclusão, Professores, Famílias) com capas na paleta; link da bio para a página "Comece por aqui". Ou seja: usar esta skill como **re-pontuação**, não como reconstrução — pontuar de novo, corrigir em ordem de pontos perdidos e dizer a nota honestamente (a maioria dos perfis fica entre 30 e 40 na primeira passada; uma nota generosa não serve para nada).
- **Sem o `rubric.json`, a rúbrica de 12 itens / 100 pontos é aplicada à mão** a partir dos critérios descritos no texto original: campo do nome (30 caracteres, `{Nome} | {o que faz, em palavras buscadas}`), primeira linha da bio (para quem é e o que muda — não cargo, não adjetivos, não lista de identidades separada por barras), os 3 fixados (melhor prova, explicação mais clara da oferta, melhor apresentação da pessoa), destaques (4 a 6, com nomes das perguntas que um comprador faz — adaptar: perguntas que um professor faz; apagar o resto), link (um destino que cumpra o que a bio prometeu), capas da grade (as 9 primeiras legíveis em miniatura; capa de Reel escolhida, não o quadro 1; 4 palavras de texto na capa deixam a grade legível num relance).
- **Nada é salvo no Instagram por esta skill:** o Douglas edita cada campo no aplicativo. Mudança de nome de perfil só pode ser feita por ele no aplicativo.
- Integrada ao repositório em `docs/ig-profile.md`.

---

# ig-profile

Almost everybody optimises the wrong thing here. The profile is not a storefront people browse. It is a **decision screen**, arrived at from one reel, and it gets about three seconds to answer one question: is there more of that here, and is it for me.

## Input

Ask the user to paste or screenshot: the name field, the handle, the bio, what the link points to, the highlight names, what is pinned, and the first nine grid covers. A screenshot of the top of the profile plus the first two grid rows is enough for a first pass.

Do not log into Instagram on their behalf.

## Score it

Read `rubric.json` in this folder. Twelve items, 100 points, each with what full marks looks like and how it usually fails. Score every item, show the table, give the total. Be honest. Most profiles land in the 30s and 40s on the first pass and a generous score is useless.

> **Nota (Douglas):** o `rubric.json` não foi copiado; aplicar a rúbrica à mão a partir dos critérios da Nota de aplicação acima.

```
PROFILE SCORE  38/100

  name field       2/12   name only, no words anyone searches
  bio first line   3/12   three nouns and a coffee emoji
  pinned three     0/10   nothing pinned
  highlights       2/8    "Random", "Life", "2023"
  grid legibility  4/8    six of nine covers are a face mid-sentence
  ...
```

## Then rewrite, in this order

Fix in descending order of points lost. Do not rewrite everything at once, the user has to actually go and change each of these.

**1. The name field (30 characters).** The bold line under the photo, not the handle. This is the field Instagram search matches against, and most accounts put a name in it and nothing else. Format that works: `{Name} | {what you do, in searched words}`. Give three options.

**2. Bio line one.** Who this is for and what changes. Not a job title, not adjectives, not a pipe-separated list of identities. The rest of the 150 characters carries one piece of proof or one plain offer.

**3. The pinned three.** Three slots, three different jobs: the best proof, the clearest explanation of the offer, the best introduction to the person. This is the highest-leverage fix on the whole profile and it takes four taps. An unpinned grid shows whatever was posted last, which is a coin flip.

**4. Highlights.** Four to six, named for the questions a buyer asks: Pricing, Results, How it works, About. Not "Random". Delete the rest.
> **Nota (Douglas):** aqui as perguntas são as de um professor: os destaques dele já são Sobre mim, Inclusão, Professores e Famílias.

**5. The link.** One destination that matches what the bio just promised. Five are allowed; two is already a menu and a menu converts worse than a door.

**6. Grid covers.** The first nine at thumbnail size. Reel covers get chosen, not left as whatever frame one was. Four words of text on a cover makes a grid readable in one glance.

## Output

Score table, then the rewrites as copy-ready blocks in fix-first order, each run through `/ig-human`. Re-score at the end and show the delta honestly. If the rewrite reaches 84 and not 98, say 84, and say what the rest needs, which is usually a grid, a story habit and a pinned post that does not exist yet. None of that is a rewrite.

Nothing is saved to Instagram by this skill. The user edits each field.
