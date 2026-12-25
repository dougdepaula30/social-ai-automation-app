# social-ai-automation-app

Automação de conteúdo para redes sociais com IA, em Python — do planejamento semanal à validação do pacote antes de publicar, com **verificação obrigatória e aprovação humana** no caminho.

Criado por **Douglas Gonçalves de Paula** (Franca/SP), pedagogo UNESP e neuropsicopedagogo em transição para a área de tecnologia. O projeto nasceu de um problema real: produzir conteúdo de inclusão escolar com constância, SEO e identidade visual consistente, sem deixar a IA publicar texto inventado.

## O problema

Criador solo que publica toda semana enfrenta três riscos: cair a constância, perder o padrão (palavra-chave, hashtags, acessibilidade) e — o mais grave — a IA gerar afirmação falsa (caso, lei ou número inventados). Este projeto ataca os três com processo, não com promessa:

1. **Planejar** — grade semanal gerada por regra, com rotação de temas e formatos.
2. **Gerar** — legendas e textos com regras de SEO embutidas no código e prompts com persona e proibições explícitas.
3. **Validar** — validador automático barra pacote fora do padrão antes do agendamento.
4. **Aprovar** — nada publica sozinho: todo conteúdo passa por aprovação humana.

## Como funciona

```
planejar_semana.py ──► gerar_legenda.py / gerar_com_gemini.py ──► validar_pacote.py ──► aprovação humana ──► publicação
   grade da semana        legenda com SEO / texto com IA          regras fixas           (fora do código)
```

### Scripts

| Script | O que faz |
|---|---|
| `scripts/planejar_semana.py` | Gera a grade semanal (3 Reels + 1 carrossel), rotacionando temas por semana par/ímpar, com dia, hora, palavra-chave e formato. |
| `scripts/gerar_legenda.py` | Gera legenda com palavra-chave na primeira linha, no máximo 5 hashtags de nicho, localização e texto alternativo sugerido. |
| `scripts/gerar_com_gemini.py` | Gera ganchos, roteiro ou legenda com o Gemini, usando persona e prompts do projeto (proibido inventar casos, leis ou números; sem clichê; 1 único CTA). |
| `scripts/validar_pacote.py` | Valida um pacote semanal em JSON: legenda até 2.200 caracteres, palavra-chave na primeira linha, até 5 hashtags, CTA presente, texto alternativo e localização. Sai com código 1 se houver erro. |

### Documentação e templates

- `docs/` — guia de conteúdo, paleta da inclusão, biblioteca de prompts (inclui a verificação cognitiva de texto gerado por IA), brandbook, métricas, direção de vídeo e métodos de formato (Reel, carrossel, story, legenda, auditoria).
- `templates/` — roteiros de Reel e carrossel.
- `tests/` — testes automatizados do gerador de legenda e do validador.

## Stack

- **Python 3.10+**, apenas biblioteca padrão nos scripts (`argparse`, `json`, `re`, `subprocess`, `datetime`, `textwrap`) — nenhuma dependência externa.
- **Gemini** (via helper local) para geração de texto no `gerar_com_gemini.py`.
- **GitHub Actions** rodando os testes a cada push/pull request.

## Como rodar

```bash
git clone https://github.com/dougdepaula30/social-ai-automation-app.git
cd social-ai-automation-app

# Grade da semana
python scripts/planejar_semana.py --semana 2026-12-07

# Legenda com SEO
python scripts/gerar_legenda.py --tema "Adaptação curricular" \
    --palavra-chave "adaptação curricular" --formato reel

# Validar um pacote semanal (JSON)
python scripts/validar_pacote.py --pacote caminho/do/pacote.json
```

O `gerar_com_gemini.py` chama um helper local do Gemini (caminho configurado na constante `GEMINI_HELPER` do script); ajuste esse caminho para o seu ambiente antes de usar. Nenhuma variável de ambiente é lida pelo código — veja `.env.example`.

## Testes

```bash
python tests/test_gerar_legenda.py
python tests/test_validar_pacote.py
# ou, com pytest:
python -m pytest tests/
```

Os testes cobrem: palavra-chave na primeira linha, teto de 5 hashtags, localização presente, gancho/corpo personalizados, CTA por formato, e as rejeições do validador (CTA ausente, sem texto alternativo, legenda longa demais).

## Estrutura

```
social-ai-automation-app/
├── README.md
├── LICENSE
├── requirements.txt        # sem dependências externas (só biblioteca padrão)
├── .env.example            # nenhuma variável exigida pelo código
├── .github/workflows/tests.yml
├── docs/                   # método, prompts, brandbook, métricas
├── scripts/                # planejar, gerar, validar
├── templates/              # roteiros de Reel e carrossel
└── tests/                  # testes automatizados
```

## Status honesto

Projeto pessoal em uso real na produção de conteúdo do autor. Escopo atual: planejamento, geração assistida e validação — a publicação em si é manual/aprovada, por decisão de projeto. Métodos de formato em `docs/` incluem material adaptado de fontes abertas citadas nos próprios arquivos.

## Licença

MIT — veja [LICENSE](LICENSE).
