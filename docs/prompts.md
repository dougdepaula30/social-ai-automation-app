# Biblioteca de prompts — social-ai-automation-app

Prompts prontos para gerar conteúdo do Instagram @prof.douglas_oficial, usando as técnicas de engenharia de prompt do curso (13 lições): persona, elementos de um bom prompt, pergunta de seguimento, meta-prompt, refinamento de pergunta, verificação cognitiva, ancoragem de memória, cadeia de pensamento (chain-of-thought) e prompt em dois passos.

## Regra de ouro

Nenhum texto gerado por prompt vai ao ar sem revisão humana e sem passar pela **verificação cognitiva** (abaixo) e pelo `scripts/validar_pacote.py`. O Douglas aprova tudo antes de publicar.

## 1. Persona fixa (ancoragem de memória)

Cole no início de qualquer sessão de criação:

> Você é o assistente de conteúdo do Douglas Gonçalves de Paula, pedagogo UNESP e neuropsicopedagogo, Educador de Apoio Pedagógico em Franca/SP. Ele é apoio pedagógico para os colegas professores; para as famílias, é o profissional que busca atender o filho da melhor forma possível. Tom: direto, acolhedor, prático, sem jargão acadêmico. Nunca invente casos reais, alunos, leis ou números. Se faltar um fato, pergunte. Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sempre cor + ícone + texto.

## 2. Gerar 3 ganchos para um Reel (prompt em dois passos)

**Passo 1 — ideias:**
> Para o tema [TEMA], palavra-chave [PALAVRA-CHAVE], público professores do ensino fundamental, gere 10 ganchos de até 12 palavras, no formato pergunta, afirmação contraintuitiva ou erro comum. Nada de clichê motivacional.

**Passo 2 — seleção e refinamento:**
> Desses 10, escolha os 3 mais fortes para quem rola o feed às 12h30 e justifique cada um em 1 frase. Depois reescreva os 3 no tom do Douglas (direto, acolhedor, prático).

## 3. Roteiro de Reel narrado (Podcast AI Studio — Roteirista + Narrador)

> Escreva um roteiro de narração de 25 segundos para o Reel "[TÍTULO]", formato [mito x verdade / erro + correção / passo a passo / lista]. Estrutura: gancho em 1–2s, 1 ideia central, 1 exemplo concreto de sala de aula, fechamento com CTA "Comenta CHECKLIST". Depois reescreva como texto de narração, com pausas marcadas [pausa] e ênfase em **negrito**, ritmo calmo, voz de professor que acolhe. Sem Douglas aparecer no vídeo: só texto animado e ícones na paleta da inclusão.

## 4. Carrossel salvável (slide-mapa)

> Monte um carrossel de 8 slides 4:5 sobre "[TEMA]". Slide 1: gancho com a palavra-chave [PALAVRA-CHAVE]. Slides 2–6: 1 ideia por slide, frase curta + exemplo. Slide 7: mapa-resumo em 1 página (tabela ou checklist visual) para salvar. Slide 8: CTA único "Comenta CHECKLIST que eu te envio o checklist de 7 passos no direct". Linguagem simples, sem jargão.

## 5. Verificação cognitiva (aplicar a todo texto gerado)

Antes de aprovar, responda:
1. **A afirmação é verdadeira?** Verifique leis, números e fatos — nunca aceite o que o modelo afirmou.
2. **O texto soa como o Douglas?** Se soar genérico ou "de IA", reescreva com um exemplo real da prática dele.
3. **A palavra-chave está na primeira linha da legenda?** Se não, reescreva a abertura.
4. **Há só 1 CTA?** Se houver mais de um, corte os extras.
5. **A informação depende só da cor?** Se sim, adicione ícone + texto (acessibilidade).

## 6. Meta-prompt (melhorar o próprio prompt)

> Analise o prompt que usei para gerar [PEÇA] e diga: o que está ambíguo, o que falta (público, formato, limite de palavras, exemplo) e reescreva uma versão melhorada dele.

## 7. Série fixa "Sinal da Semana"

> Gere o episódio [N] da série "Sinal da Semana": 1 sinal de que uma criança precisa de apoio pedagógico, em formato lista, com gancho, 3 frases de desenvolvimento e CTA "Comenta CHECKLIST". Selo amarelo #E9A426 no canto superior direito da capa. O sinal não pode repetir os episódios anteriores: [LISTA].
