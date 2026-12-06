#!/usr/bin/env python3
"""Gera legenda com SEO para o Instagram do @prof.douglas_oficial.

Uso:
    python gerar_legenda.py --tema "Adaptação curricular" \
        --palavra-chave "adaptação curricular" --formato reel

Regras aplicadas (guia de conteúdo do projeto):
- palavra-chave na primeira linha da legenda;
- no máximo 5 hashtags de nicho;
- localização Franca/SP em cada post;
- 1 ideia por peça, 1 único CTA;
- texto alternativo sugerido para acessibilidade.
"""

import argparse
import textwrap

PALAVRAS_CHAVE = [
    "inclusão escolar",
    "educação especial",
    "apoio pedagógico",
    "autismo na escola",
    "TDAH",
    "AEE",
    "adaptação curricular",
    "professor",
    "Franca/SP",
]

HASHTAGS_POR_TEMA = {
    "inclusão escolar": ["#InclusaoEscolar", "#EducacaoInclusiva", "#ApoioPedagogico"],
    "educação especial": ["#EducacaoEspecial", "#InclusaoEscolar", "#AEE"],
    "apoio pedagógico": ["#ApoioPedagogico", "#InclusaoEscolar", "#Professor"],
    "autismo na escola": ["#AutismoNaEscola", "#InclusaoEscolar", "#TEA"],
    "TDAH": ["#TDAH", "#InclusaoEscolar", "#ApoioPedagogico"],
    "AEE": ["#AEE", "#EducacaoEspecial", "#InclusaoEscolar"],
    "adaptação curricular": ["#AdaptacaoCurricular", "#InclusaoEscolar", "#ApoioPedagogico"],
    "professor": ["#Professor", "#ApoioPedagogico", "#InclusaoEscolar"],
    "Franca/SP": ["#FrancaSP", "#InclusaoEscolar", "#Educacao"],
}

GANCHOS = {
    "reel": "Você sabia que {tema} pode ser mais simples do que parece? 👇",
    "carrossel": "Desliza para o lado e entenda {tema} em poucos passos. 👉",
}

CTAS = {
    "reel": "Salva este Reel para rever depois e envia para um colega professor que precisa ver isso.",
    "carrossel": "Salva este carrossel e comenta aqui: qual passo você já aplica na sua sala?",
}


def hashtags_para(palavra_chave: str) -> list[str]:
    tags = list(HASHTAGS_POR_TEMA.get(palavra_chave.lower(), ["#InclusaoEscolar"]))
    tags.append("#FrancaSP")
    # Máximo de 5 hashtags, sem duplicar.
    vistas = []
    for tag in tags:
        if tag not in vistas:
            vistas.append(tag)
    return vistas[:5]


def gerar_legenda(tema: str, palavra_chave: str, formato: str,
                  gancho: str | None = None, corpo: str | None = None) -> str:
    gancho = gancho or GANCHOS[formato].format(tema=tema.lower())
    corpo = corpo or (
        f"{palavra_chave.capitalize()} na prática: pequenas mudanças no jeito de "
        f"ensinar fazem diferença real para a criança — e para o professor também.\n\n"
        f"Aqui no perfil eu compartilho {tema.lower()} de forma simples, "
        f"para você aplicar já na próxima aula."
    )
    cta = CTAS[formato]
    tags = " ".join(hashtags_para(palavra_chave))
    legenda = f"{palavra_chave}\n{gancho}\n\n{corpo}\n\n{cta}\n\n{tags}\n📍 Franca/SP"
    return textwrap.dedent(legenda)


def texto_alternativo(tema: str, formato: str) -> str:
    return (
        f"Texto alternativo: {'vídeo curto' if formato == 'reel' else 'carrossel'} "
        f"sobre {tema.lower()}, com texto na tela em fundo azul-marinho e "
        f"destaques nas cores da inclusão."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera legenda com SEO para o Instagram.")
    parser.add_argument("--tema", required=True, help="Tema do post. Ex.: Adaptação curricular")
    parser.add_argument("--palavra-chave", required=True, choices=PALAVRAS_CHAVE,
                        help="Palavra-chave da primeira linha da legenda.")
    parser.add_argument("--formato", required=True, choices=["reel", "carrossel"],
                        help="Formato do post.")
    parser.add_argument("--gancho", default=None,
                        help="Gancho personalizado (substitui o padrão).")
    parser.add_argument("--corpo", default=None,
                        help="Corpo personalizado da legenda (substitui o padrão).")
    args = parser.parse_args()

    print(gerar_legenda(args.tema, args.palavra_chave, args.formato,
                        gancho=args.gancho, corpo=args.corpo))
    print()
    print(texto_alternativo(args.tema, args.formato))


if __name__ == "__main__":
    main()
