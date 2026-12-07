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
│   └── direcao-video.md         # direção de cinema para Reels (6 camadas, shot list, prompts)
│   ├── narracao.md              # narração Podcast AI Studio (Roteirista, Artista, Narrador)
│   └── gpt-social-media.md      # especificação do GPT personalizado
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
