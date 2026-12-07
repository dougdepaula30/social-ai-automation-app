# Direção de vídeo — Reels @prof.douglas_oficial

Como dirigir os Reels da semana com padrão de cinema, usando vídeo generativo por IA. Base: skill ai-video-director.

## O que os Reels do Douglas são

- Verticais 9:16 (1080×1920), 15–30 segundos, cortes a cada 2,5–4 segundos.
- **Sem o Douglas aparecer e sem atores:** só texto animado e ícones sobre o fundo azul-marinho, na paleta da inclusão.
- **Nunca gerar imagem de criança real, aluno ou "antes/depois" de criança.**
- 1 Reel por semana é narrado (Podcast AI Studio): narração + música suave sem letra.
- Runway (Gen-4) está conectado e pode gerar/editar os vídeos da semana. Veo 3, Sora 2, Kling e Luma entram como prompts prontos quando o Douglas pedir.

## Fórmula cinematográfica de 6 camadas (todo prompt de vídeo)

> **[1. Enquadramento & Lente] + [2. Sujeito & Aparência Fixa] + [3. Ação & Física Temporal (Início → Meio → Fim)] + [4. Ambiente & Atmosfera] + [5. Iluminação & Color Grading] + [6. Movimento de Câmera & Estética de Película]**

## Bloco de identidade fixa (repetir literalmente em todos os prompts da sequência)

> Deep navy blue background #0F2A44, clean flat vector icons, white bold Montserrat typography, pillar accent color [azul #2E7DD1 / verde #2FA37A / amarelo #E9A426 / roxo #7B61C9], minimal composition with 30-40% negative space, calm and welcoming, soft film grain 3-6%, no photos of children, no photorealistic people.

## Regras inegociáveis

1. **1 ação por clipe (5–10s):** 1 movimento principal claro por plano — ex.: o texto do gancho entra com slow push-in enquanto o ícone do pilar aparece.
2. **Verbos de movimento precisos:** nada de "se mexe legal" — use física concreta (slow push-in, fade, slide, subtle scale).
3. **Câmera explícita, nunca aleatória:** estática (`Locked-off static tripod shot, zero camera shake`) para texto na tela; `Slow dolly-in` / `Push-in` para o gancho; `Slow pull-back reveal` para a revelação final.
4. **Image-to-Video (Kling / Runway):** o prompt descreve **só o que muda e se move** a partir do frame 1 — nunca redescreva o que já está na imagem.
5. **Veo 3:** inclua o áudio sincronizado na descrição (narração entre aspas, foley, ambiência), pois o modelo gera som junto com o vídeo.
6. **Anti-buzzwords:** proibido "4k, hyperrealistic, masterpiece, trending on artstation" — use especificações reais de câmera, película e iluminação.
7. **Negative prompt em todo plano:** `morphing hands, distorted text, unnatural fast motion, jittery camera, plastic skin, photorealistic children`.

## Fluxo de trabalho (3 etapas)

### Etapa 1: Alinhamento
Objetivo e formato (sempre Reels 9:16), duração (15–30s, cortes a cada 2,5–4s) e modelo alvo (Runway por padrão).

### Etapa 2: Shot list (decupagem plano a plano)
Para cada Reel, entregar: Shot # e duração | enquadramento e movimento de câmera | ação visual e continuidade (match cut / cut on action) | narração ou texto na tela | sound design e foley.

Exemplo (Reel de 25s, 6 shots):
| Shot | Tempo | O que acontece |
|---|---|---|
| 01 — Gancho | 0:00–0:03 | Texto do gancho em Montserrat Bold branco, slow push-in, selo do pilar no canto |
| 02 — Problema | 0:03–0:08 | Ícone + frase curta, cut on action |
| 03 — Virada | 0:08–0:14 | Mudança de cor do pilar, texto da solução entrando da esquerda |
| 04 — Exemplo | 0:14–0:20 | Exemplo concreto de sala, ícone animado |
| 05 — Porquê | 0:20–0:23 | Frase de fechamento, pull-back reveal |
| 06 — CTA | 0:23–0:25 | "Comenta CHECKLIST", static, ícone pulsando suave |

### Etapa 3: Prompts mestres (em inglês técnico)
Para cada shot: prompt principal (text-to-video ou image-to-video) + prompt de frame base opcional + negative prompt.

## Checklist de qualidade (antes de entregar qualquer Reel)

- [ ] Cada plano tem no máximo 1 movimento de câmera e 1 ação clara?
- [ ] Proporção 9:16 alinhada ao Reels?
- [ ] Bloco de identidade fixa idêntico em todos os prompts da sequência?
- [ ] O primeiro plano (0–3s) tem impacto visual ou movimento magnético?
- [ ] Clichês vazios substituídos por óptica, iluminação e física reais?
- [ ] Zonas mortas respeitadas (nada nos 250px do topo, 380px de baixo, 140px da direita)?
