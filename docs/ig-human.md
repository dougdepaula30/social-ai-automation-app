> Fonte original: https://github.com/Jakeschincariol/instagram-agent-skill — skills/ig-human/SKILL.md — conteúdo original mantido abaixo; só foram adicionadas as regras e a nota de aplicação. Os scripts `humanize.py` e `detect.py` e o arquivo `slop.json` NÃO foram copiados: só o método em texto (decisão do Douglas, 2026-12-07: "não instala, usa só o método").

## Regras do Douglas (sempre acima desta skill)

- Douglas Gonçalves de Paula é pedagogo UNESP, neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e Família da Diocese de Franca (que presta serviço ao município de Franca) até 15/12/2026. Ele é **apoio pedagógico para os colegas professores**; para as famílias, é um profissional que busca atender o filho da melhor forma possível. **Nunca** posicionar como voltado a "educadores e pais" em pé de igualdade.
- Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sem neon, sem vermelho vivo, alto contraste, sempre cor + ícone + texto.
- CTA único: "Comenta CHECKLIST". Nada é publicado ou agendado sem aprovação do Douglas.
- Nunca inventar casos, dados, números, leis ou resultados. Verificar a norma exata antes de escrever sobre legislação. Não usar imagem nem dados de alunos.

## Nota de aplicação (Douglas)

- **Esta skill é o motivo de o resto do pacote ser usável:** todo roteiro, legenda, comentário, resposta e DM passa por ela antes de ser mostrado ao Douglas. É o passo 5 do loop do `/ig-reel`, o passo 3 do loop do `/ig-caption`, e o fechamento do `/ig-comment`, `/ig-reply` e `/ig-dm`.
- **Sem os scripts, o método é manual em 3 passes:** (1) caracteres invisíveis — procurar e remover espaços de largura zero, hífens suaves, marcas de ordem de byte e espaços não separáveis que sobrevivem ao copiar-colar (o teclado não produz esses caracteres; se estão no texto, o texto foi gerado e colado); (2) tipografia — travessão vira vírgula, aspas curvas viram retas, reticências viram três pontos, e limpar a pontuação órfã que sobrar; (3) léxico de clichês — trocar palavras de estoque por palavras simples ou apagar.
- **O léxico original é em inglês e NÃO se aplica direto ao português** ("delve, leverage, robust, seamless, crucial, testament to", "in today's fast-paced world"). O método transfere; o léxico precisa ser o dele, em português. **Pendência resolvida em 07/12/2026:** o léxico pt-BR do Douglas está na seção "Léxico pt-BR do Douglas" abaixo — sem ele, o passo 3 ficava só no feeling.

### Léxico pt-BR do Douglas

Montado em 07/12/2026. O léxico original em inglês continua abaixo, como referência — o que vale para escrever em português é esta lista. Regra: ao encontrar uma destas frases num rascunho, trocar por uma palavra direta ou apagar. Nenhuma destas frases é fala do Douglas — é o que ele **nunca** diria.

**Clichês genéricos de IA/marketing (apagar ou trocar por palavra direta):**
- "no mundo acelerado de hoje" → apagar
- "em um mundo em constante mudança" → apagar
- "desbloqueie seu potencial" → apagar
- "transforme sua vida" → apagar
- "a chave para o sucesso" → apagar
- "o passo a passo definitivo" → "o passo a passo"
- "segredo revelado" → apagar (ou dizer o fato direto)
- "a verdade que ninguém te conta" → apagar (ou dizer a verdade direto)
- "você precisa conhecer" → apagar
- "não perca tempo" → apagar
- "nunca mais" → apagar (ou dizer o que muda, de fato)
- "revolucionário" → dizer o que mudou, de fato
- "mergulhe" → "veja" / apagar
- "é importante ressaltar" → apagar
- "game changer" → apagar (ou "o que mudou")

**Bloco de Instagram (pt-BR) — isca reflexa, não usar:**
- "para de rolar" → apagar
- "no vídeo de hoje" → apagar
- "segue para mais" → apagar (o CTA do Douglas é "Comenta CHECKLIST", não seguir)
- "marca alguém que precisa" → apagar
- "o algoritmo ama" → apagar
- "corre que acaba" → apagar

**Substituição simples, sempre:** trocar por uma palavra direta ("veja", "anote", "faça") ou apagar a frase. Se apagar muda o sentido, a frase era enchimento — reescrever a linha com o fato concreto (número, nome, passo) em vez de outra frase de efeito.
- **O que é sinalizado, não corrigido automaticamente:** "não é só X, é Y" / "não apenas X, mas também Y"; tríades em regra de três; linhas de pergunta retórica de uma palavra ("O resultado?"); o preâmbulo do vídeo ("neste vídeo vou te mostrar"); listas com emoji como marcador; três ou mais palavras gritadas em seguida; muros de hashtags; isca reflexa ("segue para mais", "marca alguém", "dá dois toques se..."). Isso é trabalho de reescrita à mão — reescrever cada linha sinalizada mantendo o sentido e rodar o painel de novo.
- **O painel de 5 checks (0–100, quanto maior, mais humano):** BURSTINESS (variação no tamanho das frases — frases todas do mesmo tamanho denunciam máquina); SPECIFICITY (números, nomes e marcadores concretos por 100 palavras); SLOP DENSITY (ocorrências do léxico por 100 palavras); FINGERPRINT (caracteres invisíveis, travessões e aspas curvas por 1 mil caracteres); VOICE (contrações, pessoa, sinais estruturais). O veredito pesa a média em 60% e o **pior check** em 40%, porque um sinal basta. PASS precisa de 70+ no geral e nenhum check abaixo de 55. Mostrar ao usuário o texto limpo e a nota — nunca só a nota.
- **Honestidade do autor, mantida aqui:** são 5 heurísticas locais modeladas nos sinais que os detectores públicos usam. Rodam na máquina do usuário, nada é enviado. **Não são** GPTZero, Originality, Copyleaks, Winston ou Turnitin, não chamam essas APIs e não podem prometer esses veredictos. Corrigir o que elas medem tende a mover esses números, porque medem as mesmas coisas de base. É só essa a afirmação. Nunca dizer ao usuário que o texto dele é "indetectável".
- Integrada ao repositório em `docs/ig-human.md`, com reforço em `docs/prompts.md` (verificação cognitiva, seção 5).

---

# ig-human

Two tools live in this folder and they both actually run. Use them. Do not eyeball this.

> **Nota (Douglas):** os scripts `humanize.py` e `detect.py` não foram instalados neste projeto. O método é aplicado à mão, como descrito na Nota de aplicação acima.

```bash
python3 humanize.py draft.txt --report        # clean it, show what changed
python3 detect.py draft.txt                    # score it, five checks
python3 detect.py before.txt after.txt         # prove the delta
```

Both read `slop.json`: 154 stock words and phrases with plain-English replacements, 18 invisible character classes, 11 typographic substitutions and 16 structural tells. The last block of each list is Instagram-specific, the vocabulary that only shows up in captions and voiceovers. It is meant to be edited. If the user has a word they always use that the lexicon strips, take it out of the file.

> **Nota (Douglas):** o `slop.json` não foi copiado; o léxico original é em inglês e fica como referência — o léxico pt-BR está na Nota de aplicação acima.

## Why this matters more on Instagram than it looks

Captions are short and scripts get said out loud. A written-sounding line in a 600-character caption is a larger share of the text than the same line in an essay, and a voiceover that nobody could say naturally is obvious in the first take. The tell here is not a detector flagging the post. The tell is a person scrolling past something that reads like a brand, or a creator stumbling over their own script.

## What gets fixed automatically

**1. Invisible characters.** Zero-width spaces and joiners, word joiners, soft hyphens, byte-order marks, Unicode tag characters, invisible separators, non-breaking and narrow spaces. A keyboard does not produce these. They survive copy-paste, they are invisible in every editor, and they are the most mechanical thing in generated text. `humanize.py` deletes every one, including any remaining Unicode format character it does not have a name for.

**2. Typography.** Em dash to comma, en dash to hyphen, curly quotes to straight, ellipsis to three dots, bullet character to hyphen. The em dash pass is the one that matters: it collapses the dash to a comma and then cleans up the double punctuation and orphaned periods that leaves behind.

**3. The slop lexicon.** delve, leverage, robust, seamless, crucial, testament to, "in today's fast-paced world", plus the Instagram block: "stop scrolling", "in today's video", "follow for more", "tag someone who needs this", "the algorithm loves", "run don't walk". Each swapped for a plain word or deleted, with capitalisation preserved and URLs left untouched.

## What does NOT get fixed automatically

Structural tells get **flagged, not rewritten**, because changing the shape of a sentence needs judgement:

- "It's not just X, it's Y" and "not only X but also Y"
- Rule-of-three triads
- Rhetorical one-word question lines: "The result?"
- The video preamble: "in this video I'm going to show you"
- Emoji bullet lists
- Three or more shouted words in a row
- Hashtag walls
- Reflex bait: "follow for more", "tag someone who", "double tap if"

That list is your job. Rewrite each flagged line by hand, keeping the meaning, then re-run `detect.py`. This is the part that moves the score from REVIEW to PASS, and it is the part a script cannot do.

## The five checks

`detect.py` scores five signals 0-100, higher is more human:

| check | what it measures | machine looks like |
| --- | --- | --- |
| BURSTINESS | sentence-length variation | every sentence the same length |
| SPECIFICITY | numbers, names, concrete markers per 100 words | abstract nouns, no figures |
| SLOP DENSITY | lexicon hits per 100 words | stock vocabulary |
| FINGERPRINT | invisible chars, em dashes, curly quotes per 1k chars | typographically perfect |
| VOICE | contractions, person, structural tells | no contractions, staged reveals |

The verdict weights the mean at 60% and the **weakest single check** at 40%, because one signal is enough. PASS needs an overall of 70+ with no check below 55.

## Say this honestly

These are five local heuristics modelled on the signals public detectors key on. They run entirely on the user's machine and nothing is uploaded. They are **not** GPTZero, Originality, Copyleaks, Winston or Turnitin, they do not call those APIs, and they cannot promise those verdicts. Fixing what they measure does tend to move those numbers, because they are measuring the same underlying things. That is the claim. Do not make a bigger one on the user's behalf, and do not tell a user their text is undetectable.

## Order of operations

1. `humanize.py draft.txt -o clean.txt --report`
2. Read the structural flags. Rewrite those lines yourself.
3. `detect.py draft.txt clean.txt` to show the before and after.
4. If the verdict is not PASS, fix the weakest check named in the output and go again. Two rounds is normal. Five means the draft was written by formula, and the fix is a different draft, not more passes.
5. Show the user the cleaned text and the score. Never the score alone.
