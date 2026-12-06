"""Testes do gerador de legenda (scripts/gerar_legenda.py).

Uso:
    python -m pytest tests/test_gerar_legenda.py
    # ou, sem pytest:
    python tests/test_gerar_legenda.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from gerar_legenda import gerar_legenda, hashtags_para  # noqa: E402


def test_palavra_chave_na_primeira_linha():
    legenda = gerar_legenda("Rotina previsível", "autismo na escola", "reel")
    assert legenda.splitlines()[0] == "autismo na escola"


def test_no_maximo_5_hashtags():
    assert len(hashtags_para("autismo na escola")) <= 5
    assert len(hashtags_para("inclusão escolar")) <= 5


def test_localizacao_presente():
    legenda = gerar_legenda("Adaptação curricular", "adaptação curricular", "carrossel")
    assert "Franca/SP" in legenda


def test_gancho_e_corpo_personalizados():
    legenda = gerar_legenda(
        "Tema X", "inclusão escolar", "reel",
        gancho="Gancho personalizado.",
        corpo="Corpo personalizado.",
    )
    assert "Gancho personalizado." in legenda
    assert "Corpo personalizado." in legenda


def test_cta_diferente_por_formato():
    reel = gerar_legenda("Tema", "TDAH", "reel")
    carrossel = gerar_legenda("Tema", "TDAH", "carrossel")
    assert "Salva este Reel" in reel
    assert "Salva este carrossel" in carrossel


if __name__ == "__main__":
    for nome, fn in list(globals().items()):
        if nome.startswith("test_"):
            fn()
            print(f"OK: {nome}")
    print("Todos os testes passaram.")
