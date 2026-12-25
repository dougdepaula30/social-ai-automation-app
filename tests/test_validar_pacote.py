"""Testes do validador do pacote (scripts/validar_pacote.py).

Uso:
    python tests/test_validar_pacote.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from validar_pacote import validar_post  # noqa: E402

POST_OK = {
    "titulo": "Rotina previsível",
    "palavra_chave": "autismo na escola",
    "legenda": (
        "autismo na escola\n"
        "Rotina previsível muda o dia da criança. Comenta INCLUSÃO "
        "que eu te envio os 7 passos da inclusão na prática no direct.\n"
        "Franca/SP\n#inclusaoescolar #autismo #apoioescolar"
    ),
    "alt_text": "Texto branco sobre fundo azul-marinho: rotina previsível.",
}


def test_post_valido_passou():
    assert validar_post(POST_OK) == []


def test_palavra_chave_fora_da_primeira_linha():
    post = dict(POST_OK, legenda=POST_OK["legenda"].replace("autismo na escola\n", "", 1))
    assert any("primeira linha" in e for e in validar_post(post))


def test_mais_de_5_hashtags():
    post = dict(POST_OK, legenda=POST_OK["legenda"] + " #a #b #c")
    assert any("hashtags" in e for e in validar_post(post))


def test_sem_cta():
    post = dict(POST_OK, legenda=POST_OK["legenda"].replace("Comenta INCLUSÃO ", ""))
    assert any("CTA" in e for e in validar_post(post))


def test_sem_alt_text():
    post = dict(POST_OK, alt_text="")
    assert any("alternativo" in e for e in validar_post(post))


def test_legenda_muito_longa():
    post = dict(POST_OK, legenda="x" * 2201)
    assert any("caracteres" in e for e in validar_post(post))


if __name__ == "__main__":
    for nome, fn in list(globals().items()):
        if nome.startswith("test_"):
            fn()
            print(f"OK: {nome}")
    print("Todos os testes passaram.")
