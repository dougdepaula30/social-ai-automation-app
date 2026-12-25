"""Validador do pacote semanal do Instagram.

Verifica, para cada post do pacote, as regras fixas do projeto:
- legenda com no máximo 2200 caracteres
- palavra-chave na primeira linha da legenda
- no máximo 5 hashtags
- 1 único CTA ("Comenta INCLUSÃO que eu te envio os 7 passos da inclusão na prática no direct")
- texto alternativo sugerido presente
- localização Franca/SP presente

Uso:
    python scripts/validar_pacote.py --pacote caminho/do/pacote.json

Formato do pacote (JSON):
    {"posts": [{"titulo": "...", "palavra_chave": "...",
                "legenda": "...", "alt_text": "..."}]}
"""

import argparse
import json
import re
import sys

MAX_LEGENDA = 2200
MAX_HASHTAGS = 5
CTA = "Comenta INCLUSÃO que eu te envio os 7 passos da inclusão na prática no direct"
LOCAL = "Franca/SP"


def validar_post(post: dict) -> list[str]:
    erros = []
    legenda = post.get("legenda", "")
    palavra = post.get("palavra_chave", "")

    if len(legenda) > MAX_LEGENDA:
        erros.append(f"legenda com {len(legenda)} caracteres (máx. {MAX_LEGENDA})")
    if palavra and legenda.splitlines()[0].strip().lower() != palavra.lower():
        erros.append("palavra-chave não está na primeira linha da legenda")
    hashtags = re.findall(r"#\w+", legenda)
    if len(hashtags) > MAX_HASHTAGS:
        erros.append(f"{len(hashtags)} hashtags (máx. {MAX_HASHTAGS})")
    if CTA.lower() not in legenda.lower():
        erros.append(f"CTA '{CTA}' ausente")
    if not post.get("alt_text"):
        erros.append("texto alternativo ausente")
    if LOCAL not in legenda:
        erros.append(f"localização {LOCAL} ausente")
    return erros


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida o pacote semanal do Instagram.")
    parser.add_argument("--pacote", required=True, help="caminho do JSON do pacote")
    args = parser.parse_args()

    with open(args.pacote, encoding="utf-8") as f:
        pacote = json.load(f)

    total_erros = 0
    for post in pacote.get("posts", []):
        erros = validar_post(post)
        titulo = post.get("titulo", "?")
        if erros:
            total_erros += len(erros)
            print(f"✗ {titulo}")
            for e in erros:
                print(f"  - {e}")
        else:
            print(f"✓ {titulo}")
    print(f"\n{total_erros} erro(s) em {len(pacote.get('posts', []))} post(s).")
    return 1 if total_erros else 0


if __name__ == "__main__":
    sys.exit(main())
