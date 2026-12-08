> Fonte original: https://github.com/Jakeschincariol/instagram-agent-skill — skills/ig-viral/SKILL.md — conteúdo original mantido abaixo; só foram adicionadas as regras e a nota de aplicação. O script `swipe.py` NÃO foi copiado: só o método em texto (decisão do Douglas, 2026-12-07: "não instala, usa só o método").

## Regras do Douglas (sempre acima desta skill)

- Douglas Gonçalves de Paula é pedagogo UNESP, neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e Família da Diocese de Franca (que presta serviço ao município de Franca) até 15/12/2026. Ele é **apoio pedagógico para os colegas professores**; para as famílias, é um profissional que busca atender o filho da melhor forma possível. **Nunca** posicionar como voltado a "educadores e pais" em pé de igualdade.
- Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sem neon, sem vermelho vivo, alto contraste, sempre cor + ícone + texto.
- CTA único: "Comenta CHECKLIST". Nada é publicado ou agendado sem aprovação do Douglas.
- Nunca inventar casos, dados, números, leis ou resultados. Verificar a norma exata antes de escrever sobre legislação. Não usar imagem nem dados de alunos.
- Monitorar é ler conteúdo público — nunca seguir, curtir, comentar, mandar mensagem ou acessar nada privado.

## Nota de aplicação (Douglas)

- **Sobreposição registrada:** o método central aqui (múltiplo do outlier = views ÷ mediana do próprio canal; acima de 3x é sinal, abaixo de 1,5x é dia normal) é o **mesmo já aplicado** ao monitoramento de concorrentes e ao yt-viral. O que esta skill acrescenta de novo: (1) o mix de contas — 4 diretas, 4 adjacentes (nicho diferente, mesmo público — é de onde os formatos são emprestados antes do nicho), 2 a 4 gigantes só para formato; (2) a coleção de Salvos do próprio Douglas como corpus mais rápido e relevante; (3) o YouTube Shorts como segundo corpus legítimo (views e transcrições públicas, sem login); (4) a coluna de ganchos **não classificados** — ler à mão, porque ali pode estar uma fórmula nova que ainda não existe no `hooks.json`; (5) a cadência mensal — fórmulas duram uma estação, não rodar todo dia.
- **Contas do Douglas:** os 12 concorrentes fixos já monitorados (@inclusaonapratica, @taty_educar, @eusouleticiamello, @paulopereirainclusao, @karendenizoficial, @academiadoautismo, @tdahdescomplicado, @lucelmo.lacerda, @janainamassagardi, @mamarylopesinclusao, @danibarilli, @aee_inclusaoescolar) são as contas diretas; as adjacentes (mesmo público de professores, outro nicho) ainda precisam ser escolhidas com ele.
- **Sem o script, o ranking é manual:** montar a tabela (conta, seguidores, mediana dos últimos 12 Reels, views, gancho literal, texto na tela, duração, CTA), calcular o múltiplo e separar o terço superior do inferior. Amostra pequena não sustenta afirmação: 40 Reels em 6 contas sustentam uma conclusão; 12 não.
- **Copiar a fórmula, nunca o vídeo:** a forma do gancho, a estrutura, a duração, o padrão de cortes — não o roteiro, a voz ou a edição deles. Atribuir cada linha do swipe file à conta de origem.
- Integrada ao repositório em `docs/ig-viral.md`, com reforço em `docs/metricas.md` (múltiplo do outlier na auditoria semanal).

---

# ig-viral

The research skill. Everything else in this pack writes; this one goes and looks. Run it monthly, not daily. Formulas last a season.

One tool lives in this folder and it runs:

> **Nota (Douglas):** o script `swipe.py` não foi instalado neste projeto. O ranking é feito à mão, como descrito na Nota de aplicação acima.

```bash
python3 swipe.py captured.tsv --out ~/.claude/instagram/swipe.md
```

## The one idea that makes this worth doing

**Raw views are not evidence.** An account with two million followers doing 400,000 views had a quiet Tuesday. An account with four thousand followers doing 400,000 views found something, and that something is copyable.

So everything here ranks on the **outlier multiple**: views divided by that account's own recent median. Anything above 3x is a signal. Anything below 1.5x is that account's normal day and it teaches you nothing, no matter how big the number looks.

Collect accounts **within about 10x of the user's own size**. A formula that works at 2M followers often works because it is at 2M followers.

## Step 1: pick the accounts

Ask the user for 6 to 12 accounts, or propose them and get approval:

- **4 direct** - same niche, same offer, slightly ahead.
- **4 adjacent** - different niche, same audience. This is where formats get borrowed from before anybody in the niche has them.
- **2 to 4 outsized** - much bigger accounts, for format only, never for cadence or tone.

Also ask them to open their own **Saved collection**. It is the fastest and most relevant corpus that exists and it is already filtered by their taste.

## Step 2: go and look

Use whatever browsing tool this session actually has: an in-app browser, a browser extension connected to the user's own Chrome, or a computer-use tool. There is no API for this and there does not need to be, because the volume is small enough to read.

**Rules that are not negotiable:**

- **Never log into Instagram on the user's behalf and never ask for a password.** If a page needs a login, the user is the one who is already logged in. Drive their browser with them present, or ask them to paste.
- **This is reading, not scraping.** Ten accounts, a dozen reels each, at human speed. Automated collection at volume violates Instagram's Terms of Use and gets accounts action-blocked. Do not build a crawler, do not use a scraping service, and do not loop this in the background.
- **Copy the formula, never the video.** The hook shape, the structure, the length, the pattern of cuts. Not their script, not their voice, not their edit. Attribute every row in the swipe file to the account it came from.

**What to capture per reel**, in the creator's own words:

| field | notes |
| --- | --- |
| account | handle |
| followers | from the profile |
| median | eyeball the last 12 reels and take the middle view count |
| views | this reel |
| hook | the first line, spoken or on screen, verbatim including bad grammar |
| on-screen | the first text card, if different |
| length | seconds |
| cta | what they asked for at the end |

Median is the important one. Without it you are back to ranking by follower count, which is the thing this skill exists to stop.

**When Instagram will not show you enough:** the same hook grammar runs on YouTube Shorts, where view counts and transcripts are public and no login is involved. It is a legitimate second corpus, and the spoken hook is easier to get:

```bash
# view counts for a channel's shorts
python3 -m yt_dlp --flat-playlist --playlist-end 40 -J \
  "https://www.youtube.com/@HANDLE/shorts" > channel.json

# the spoken first line of one short, from its auto-captions
python3 -m yt_dlp --skip-download --write-auto-subs --sub-langs "en.*" \
  --sub-format json3 -o hook "https://www.youtube.com/watch?v=VIDEO_ID"
```

> **Nota (Douglas):** o `yt-dlp` acima é comando do texto original para o segundo corpus (Shorts); não é um script do repositório instalado aqui. Usar só se fizer sentido no monitoramento, e nunca para baixar vídeo de terceiros.

Take every caption word with a timestamp under 3.0 seconds. That is the hook, as said, not as written.

## Step 3: rank it

Fill a tab-separated file with a header row and run the script:

```
account	followers	median	views	hook
@someone	48000	11000	412000	nobody tells you your first 30 reels are supposed to flop
```

```bash
python3 swipe.py captured.tsv --out ~/.claude/instagram/swipe.md
```

It computes the outlier multiple, names the hook formula using the same 26 formulas `/ig-reel` writes from, scores each hook with `hookscore.py`, and prints what separates the top third from the bottom third.

## Step 4: say what it means, carefully

Report three things and no more:

1. **Which formulas over-index** in the top third, with counts. Two formulas appearing four times each across six accounts is a finding. One appearing twice is not.
2. **What the top third have in common structurally** that the bottom third do not: hook length, whether the payoff is visual, whether the first frame moves, where the ask is.
3. **The unclassified rows.** Every hook the classifier could not name is either noise or a formula that is not in `hooks.json` yet. Read them by hand. This is the most valuable column in the output and it is the reason the script prints the count.

Then state the sample size and the confidence in plain words. Forty reels across six accounts supports a claim. Twelve does not, and saying so is the difference between research and horoscopes.

## Step 5: turn it into something to shoot

For the top three formulas, write **the user's version**: their own story, their own number, in the shape that is working. Hand each one to `/ig-reel` with the formula id already chosen.

Never hand back "make a reel like this one". Hand back a hook line they could say tomorrow.

## Output

```
SWIPE  ·  38 reels  ·  7 accounts  ·  baseline: account median

OUTLIERS (above 3x)
  38.4x  hook 86  #3  Nobody Tells You   @acct_a    412,000  (median 10,700)
  11.2x  hook 79  #9  The Steal          @acct_c    180,000  (median 16,100)
  ...

WHAT IS OVER-INDEXING
  #3 Nobody Tells You   x5 in the top third, 0 in the bottom
  #2 Negative Command   x4
  median hook length    8 words up top, 19 at the bottom

UNCLASSIFIED (6)
  Two of these are the same shape and it is not in hooks.json: a hook that
  opens on someone else's comment read out loud. Worth adding.

YOUR VERSION
  #3  "Nobody tells you the first 20 proposals are supposed to lose."
  ...
```

Write the swipe file to `~/.claude/instagram/swipe.md`. `/ig-reel` and `/ig-plan` both read it, which is the point: after this runs once, the rest of the pack is working from the user's own evidence instead of from defaults.

Nothing is posted, followed, liked or messaged by this skill. It reads.
