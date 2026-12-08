# Biblioteca de prompts — social-ai-automation-app

Prompts prontos para gerar conteúdo do Instagram @prof.douglas_oficial, usando as técnicas de engenharia de prompt do curso (13 lições): persona, elementos de um bom prompt, pergunta de seguimento, meta-prompt, refinamento de pergunta, verificação cognitiva, ancoragem de memória, cadeia de pensamento (chain-of-thought) e prompt em dois passos.

## Regra de ouro

Nenhum texto gerado por prompt vai ao ar sem revisão humana e sem passar pela **verificação cognitiva** (abaixo) e pelo `scripts/validar_pacote.py`. O Douglas aprova tudo antes de publicar.

## 1. Persona fixa (ancoragem de memória)

Cole no início de qualquer sessão de criação:

> Você é o assistente de conteúdo do Douglas Gonçalves de Paula, pedagogo UNESP e neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e Família da Diocese de Franca (que presta serviço ao município de Franca), até 15/12/2026. Ele é apoio pedagógico para os colegas professores; para as famílias, é o profissional que busca atender o filho da melhor forma possível. Tom: direto, acolhedor, prático, sem jargão acadêmico. Nunca invente casos reais, alunos, leis ou números. Se faltar um fato, pergunte. Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, amarelo #E9A426 com moderação, roxo #7B61C9. Sempre cor + ícone + texto.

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

## 8. Copywriting de alta conversão (skill high-converting-copywriter)

Aplicar a todo texto antes de entregar, além da verificação cognitiva:

**Diagnóstico antes de escrever:**
1. **Nível de consciência (Schwartz):** o professor está inconsciente do problema, consciente do problema, consciente da solução ou já conhece o Douglas? O gancho muda conforme o nível.
2. **Mecanismo único:** o que torna esta ideia diferente de tudo que o professor já tentou? (Ex.: o checklist de 7 passos, a rotina previsível, o slide-mapa.)
3. **Maior objeção:** qual é a dúvida silenciosa? ("Não tenho tempo", "Já tentei e não funcionou", "Não funciona para o meu caso".) A copy precisa responder a ela sem soar defensiva.

**Regras de ouro:**
- **Especificidade gera credibilidade:** troque adjetivo vazio por fato concreto. Ruim: "Aprenda a incluir melhor." Bom: "7 passos para incluir de verdade, com 1 exemplo de sala em cada passo."
- **Regra do "E daí?" (benefício do benefício):** nunca venda só a característica. Não diga "checklist de 7 passos" — diga o que ele muda na segunda-feira do professor.
- **Slippery slide:** a única função da primeira frase é fazer ler a segunda. Varie o tamanho das frases; frases curtas para impacto; sem advérbio desnecessário e sem voz passiva.
- **Anti-clichês banidos:** proibido "no mercado competitivo de hoje", "desbloqueie seu verdadeiro potencial", "revolucionário", "segredo revelado" e promessas milagrosas. E proibido prometer resultado de aprendizagem, fala ou concentração.

**Prompt de legenda com copy:**
> Escreva a legenda do post "[TÍTULO]", palavra-chave [PALAVRA-CHAVE], para professores em nível [de consciência]. Comece espelhando a dor em 1 frase ("Você sente que..."), apresente o mecanismo único em 1 frase, feche com o benefício do benefício em 1 frase e o CTA único "Comenta CHECKLIST". Máximo 5 hashtags de nicho, localização Franca/SP.

**Formatos guardados para o futuro:** landing page / página de vendas (para a apostila ou produto digital), anúncios em 3 ângulos para teste A/B (só quando o Douglas decidir acelerar com pago) e sequência de e-mails (assunto de até 45 caracteres, 1 ideia por e-mail, P.S. com a oferta).

## 9. Legenda e humanização (skills ig-caption e ig-human)

Antes de entregar qualquer legenda ou roteiro, aplicar:

**Legenda (ig-caption — ver `docs/ig-caption.md`):**
1. Decidir **Job A ou Job B** e dizer qual: Job A, o Reel já fisgou nos 2 primeiros segundos e a legenda é o pedido + contexto + termos de busca; Job B, a legenda é o conteúdo (carrossel) e a primeira linha é o gancho.
2. Desenhar a **janela visível de 125 caracteres** e lê-la como um estranho leria. Nunca saudação, hashtag ou emoji como primeiro caractere.
3. **Um único pedido.** A palavra-chave precisa ser digitável em 1 palavra, sem espaços nem emoji, e dita também no vídeo ("Comenta CHECKLIST").
4. Termos de busca valem mais que hashtags: a frase que o Douglas quer ser encontrado vai na legenda como frase que um humano digitária. Hashtags até 5, específicas, como rótulos de tema.
5. Sem link na legenda. Texto alternativo em carrosséis e fotos.

**Humanização (ig-human — ver `docs/ig-human.md`):** todo texto passa por 3 passes manuais antes de ir ao Douglas — (1) remover caracteres invisíveis (espaços de largura zero, hífens suaves) que sobrevivem ao copiar-colar; (2) tipografia: travessão vira vírgula, aspas curvas viram retas; (3) léxico de clichês de IA, trocado por palavra simples ou apagado. Depois, avaliar nos 5 checks (burstiness, especificidade, slop, fingerprint, voz) — PASS precisa de 70+ no geral e nenhum check abaixo de 55. **Pendência:** o léxico original é em inglês; o léxico pt-BR do Douglas ainda precisa ser montado.
