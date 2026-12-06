#!/usr/bin/env python3
"""Planeja a grade semanal do Instagram @prof.douglas_oficial.

Uso:
    python planejar_semana.py
    python planejar_semana.py --semana 2026-12-07

Regras aplicadas (guia de conteúdo):
- 3 Reels + 1 carrossel por semana, 1 ideia por peça;
- 1 Reel por semana em formato narração (Podcast AI Studio);
- formatos rotacionados (mito x verdade, erro + correção, passo a passo, lista, antes/depois);
- temas nascem de dores concretas do professor em sala;
- publicação entre 12h e 15h, America/Sao_Paulo.
"""

import argparse
import datetime

# (tema, palavra-chave, formato) — cada tema nasce de uma dor real em sala.
TEMAS = [
    ("A criança não acompanha a turma — e agora?", "inclusão escolar", "mito x verdade"),
    ("3 erros ao adaptar uma atividade", "adaptação curricular", "erro + correção"),
    ("Rotina previsível para crianças autistas", "autismo na escola", "passo a passo"),
    ("5 sinais de que uma criança precisa de apoio pedagógico", "apoio pedagógico", "lista"),
    ("Antes e depois: a mesma atividade, adaptada", "adaptação curricular", "antes/depois"),
    ("O que o AEE faz (e o que não faz)", "AEE", "mito x verdade"),
    ("TDAH na sala: o que funciona de verdade", "TDAH", "erro + correção"),
    ("Como falar com a família sobre o PDI", "educação especial", "passo a passo"),
]

DIAS = [
    ("Segunda", "12:30", "Reel 1"),
    ("Terça", "13:00", "Carrossel"),
    ("Quinta", "12:30", "Reel 2 (narração)"),
    ("Sábado", "13:00", "Reel 3"),
]


def planejar(segunda: datetime.date) -> str:
    # Rotaciona os temas por semana: semanas pares usam os 4 primeiros temas,
    # semanas ímpares os 4 seguintes, para não repetir a mesma grade toda semana.
    inicio = (segunda.isocalendar()[1] % 2) * 4
    linhas = [f"# Semana de {segunda.strftime('%d/%m/%Y')} — @prof.douglas_oficial", ""]
    for i, (dia, hora, slot) in enumerate(DIAS):
        tema, palavra, formato = TEMAS[(inicio + i) % len(TEMAS)]
        data = segunda + datetime.timedelta(days=["Segunda", "Terça", "Quinta", "Sábado"].index(dia))
        linhas.append(f"## {dia} {data.strftime('%d/%m')} às {hora} — {slot}")
        linhas.append(f"- Tema: {tema}")
        linhas.append(f"- Palavra-chave: {palavra}")
        linhas.append(f"- Formato: {formato}")
        linhas.append(f"- Localização: Franca/SP")
        linhas.append("")
    linhas.append("Stories quase diários (3 a 7 quadros): bastidores, pergunta ao professor, enquete.")
    linhas.append("Nada publica sem aprovação do Douglas no chat.")
    return "\n".join(linhas)


def main() -> None:
    parser = argparse.ArgumentParser(description="Planeja a grade semanal do Instagram.")
    parser.add_argument("--semana", default=None,
                        help="Segunda-feira da semana, formato AAAA-MM-DD. Padrão: próxima segunda.")
    args = parser.parse_args()

    if args.semana:
        segunda = datetime.date.fromisoformat(args.semana)
    else:
        hoje = datetime.date.today()
        segunda = hoje + datetime.timedelta(days=(7 - hoje.weekday()) % 7 or 7)
    print(planejar(segunda))


if __name__ == "__main__":
    main()
