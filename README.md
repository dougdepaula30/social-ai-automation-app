# social-ai-automation-app

Automação de redes sociais com IA — do planejamento à publicação, com foco em **inclusão escolar na prática**.

Criado por **Douglas Gonçalves de Paula** — pedagogo UNESP, neuropsicopedagogo e Educador de Apoio Pedagógico (Franca/SP).

## 🎯 O que este projeto faz

1. **Preparação semanal de conteúdo** — 3 Reels + 1 carrossel por semana, com gancho nos primeiros segundos, texto na tela e 1 ideia por peça.
2. **Legendas com SEO** — palavra-chave na primeira linha, no máximo 5 hashtags de nicho e localização (Franca/SP).
3. **Identidade visual da inclusão** — paleta fixa: azul-marinho `#0F2A44`, azul `#2E7DD1`, verde `#2FA37A`, amarelo `#E9A426` (com moderação) e roxo `#7B61C9`. Sempre cor + ícone + texto, nunca só cor.
4. **Nada publica sozinho** — todo conteúdo passa por aprovação humana antes de ir ao ar.

## 🗂️ Estrutura (planejada)

```
social-ai-automation-app/
├── README.md
├── docs/
│   ├── guia-de-conteudo.md      # formatos, ganchos, SEO, paleta e táticas dos concorrentes
│   ├── paleta-da-inclusao.md    # cores, pilares e acessibilidade
│   ├── prompts.md               # biblioteca de prompts (persona, ganchos, verificação cognitiva)
│   ├── brandbook.md             # identidade visual em 6 pilares (tokens, tipografia, grid, feed)
│   ├── metricas.md              # funil de atenção, benchmarks, linha de base, auditoria semanal
│   ├── automacao-dm.md          # funil CHECKLIST (envio manual), fluxos B e C futuros
│   ├── direcao-video.md         # direção de cinema para Reels (6 camadas, shot list, prompts)
│   ├── narracao.md              # narração Podcast AI Studio (Roteirista, Artista, Narrador)
│   ├── gpt-social-media.md      # especificação do GPT personalizado
│   ├── ig-reel.md               # Reel a partir de 1 ideia: 26 fórmulas de gancho, roteiro, beat sheet
│   ├── ig-viral.md              # pesquisa de virais no nicho por múltiplo do outlier (método)
│   ├── ig-caption.md            # legenda: janela de 125 caracteres, Job A/B, máx. 5 hashtags
│   ├── ig-carousel.md           # carrossel 6–10 slides: capa, slide 2, recap salvável, CTA
│   ├── ig-story.md              # stories diários: sequência, figurinhas, funil de DM
│   ├── ig-profile.md            # perfil: rúbrica de 12 itens / 100 pontos, reescrita
│   ├── ig-plan.md               # plano semanal: mix Prova/Ensinar/Opinião/História/Oferta
│   ├── ig-human.md              # humanizador: tirar a marca de IA do texto (método, sem scripts)
│   ├── ig-comment.md            # comentários em posts de outros: 9 tipos (só com aprovação)
│   ├── ig-reply.md              # triagem dos comentários nos próprios posts (6 baldes)
│   ├── ig-dm.md                 # DMs: entrega da palavra-chave, abordagem morna, collab
│   ├── ig-repurpose.md          # 1 material longo vira 1 semana de posts
│   ├── ig-audit.md              # auditoria pós-publicação: outlier, envios, retenção aos 3 s
│   └── voice-douglas.md         # perfil de voz do Douglas (toda skill ig-* lê este arquivo)
├── scripts/
│   ├── gerar_legenda.py         # legenda + hashtags a partir de tema e palavra-chave
│   ├── gerar_com_gemini.py      # ganchos, roteiro e legenda com o Gemini
│   ├── planejar_semana.py       # grade semanal: 3 Reels + 1 carrossel (rotação de temas)
│   └── validar_pacote.py        # valida o pacote semanal antes do agendamento
├── templates/
│   ├── reel.md                  # roteiro de Reel v2 (shot list com câmera, som e prompts de vídeo)
│   └── carrossel.md             # roteiro de carrossel (slide 1 = gancho)
└── tests/
    ├── test_gerar_legenda.py    # testes automatizados do gerador de legenda
    └── test_validar_pacote.py   # testes automatizados do validador
```

## 🧩 Skills do Instagram (pacote ig-*, método em texto)

Treze skills do repositório [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) (MIT), integradas em 07/12/2026 **só como método em texto** — decisão do Douglas: os scripts Python do pacote (`hookscore.py`, `beats.py`, `caption.py`, `humanize.py`, `detect.py`, `swipe.py`) e os arquivos `.json` (`hooks.json`, `rubric.json`, `slop.json`) **não foram copiados nem rodados**. O que cada uma acrescenta:

| Skill | O que acrescenta |
|---|---|
| `ig-reel` | 26 fórmulas de gancho (transcritas no apêndice), roteiro com gancho em 1–2 s, texto na tela separado, beat sheet manual e loop. Atenção: o escore do autor pega ganchos ruins (AUC 0,83) mas **não escolhe vencedores** (AUC 0,56) — usar para matar ganchos fracos, não como previsão de viralização. |
| `ig-viral` | Pesquisa mensal de virais por múltiplo do outlier (mesmo método do yt-viral): mix 4 diretas / 4 adjacentes / 2–4 gigantes, coleção de Salvos como corpus, Shorts como segundo corpus e a coluna de ganchos não classificados. |
| `ig-caption` | Janela visível de 125 caracteres e decisão Job A (o Reel já fisgou) ou Job B (a legenda é o conteúdo) antes de escrever. |
| `ig-carousel` | Slide 2 como segunda capa, slide de recap como o que se printa e envia, @ em todo slide. Artes no Canva. |
| `ig-story` | Sequência diária de 3–7 quadros com o pedido no quadro 4, o trabalho de cada figurinha e o funil de DM honesto ("eles agem primeiro"). |
| `ig-profile` | Rúbrica de 12 itens / 100 pontos para re-pontuar o perfil (já otimizado em dez/2026) e corrigir em ordem de pontos perdidos. |
| `ig-plan` | Mix semanal Prova / Ensinar / Opinião / História / Oferta e rodada de engajamento de 20 min/dia com 10 contas. |
| `ig-human` | Tirar a marca de IA do texto: caracteres invisíveis, tipografia e léxico de clichês, com painel de 5 checks (PASS: 70+, nenhum check abaixo de 55). O léxico original é em inglês — o léxico pt-BR do Douglas ainda precisa ser montado. |
| `ig-comment` | 9 tipos de comentário em posts de outros — **só com aprovação caso a caso do Douglas**, nunca automático. |
| `ig-reply` | Triagem dos comentários nos próprios posts em 6 baldes (KEYWORD / LEAD / SUBSTANCE / QUESTION / SUPPORT / NOISE); pergunta frequente vira Reel (fórmula #16). |
| `ig-dm` | Formato exato da entrega da palavra-chave (material primeiro, sem portão) e follow-ups +4/+10 dias para abordagem morna e collab. Para o CHECKLIST vale o follow-up de 20–23h do `automacao-dm.md`. |
| `ig-repurpose` | Extrair (não resumir) de 1 material longo: afirmações, números, histórias, mecanismos, erros e frases citáveis — cada um vira 1 post que fica em pé sozinho. |
| `ig-audit` | Auditoria pós-publicação: múltiplo do outlier, envios por alcance, retenção aos 3 s e a distinção "views sem seguidores = problema de perfil; sem views = problema de gancho". |

O perfil de voz que todas leem está em `docs/voice-douglas.md`, preenchido com frases reais dos pacotes das semanas 07/12 e 14/12.

## 🚦 Status

- [x] Repositório criado
- [ ] README publicado (este arquivo)
- [ ] `scripts/gerar_legenda.py` — primeira versão
- [ ] `docs/guia-de-conteudo.md`
- [ ] Primeiro teste com a grade real da semana

## 🧩 Palavras-chave do projeto

`inclusão escolar`, `educação especial`, `apoio pedagógico`, `autismo na escola`, `TDAH`, `AEE`, `adaptação curricular`, `Franca/SP`

## 🔗 Onde me encontrar

- Instagram: [@prof.douglas_oficial](https://www.instagram.com/prof.douglas_oficial/)
- LinkedIn: [linkedin.com/in/douglas-goncalves-de-paula-a9211a197](https://linkedin.com/in/douglas-goncalves-de-paula-a9211a197/)
