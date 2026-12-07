"""Gera conteúdo do Instagram com o Gemini, usando as regras do projeto.

Usa a persona do Douglas e a biblioteca de prompts (docs/prompts.md) para
gerar ganchos, roteiros ou legendas. Nada é publicado por aqui: tudo passa
pela aprovação do Douglas antes de agendar.

Uso:
    python scripts/gerar_com_gemini.py --tema "TDAH na sala" \
        --palavra-chave "TDAH" --tipo ganchos
    python scripts/gerar_com_gemini.py --tema "Rotina previsível" \
        --palavra-chave "autismo na escola" --tipo roteiro
    python scripts/gerar_com_gemini.py --tema "3 erros ao adaptar" \
        --palavra-chave "adaptação curricular" --tipo legenda

Tipos: ganchos, roteiro, legenda.
"""

import argparse
import subprocess
import sys

GEMINI_HELPER = "/home/hatch/workspace/custom-connectors/custom.gemini/bin/generate_content.py"

PERSONA = (
    "Você é o assistente de conteúdo do Douglas Gonçalves de Paula, pedagogo UNESP "
    "e neuropsicopedagogo, Educador de Apoio Pedagógico na Pastoral do Menor e "
    "Família da Diocese de Franca (que presta serviço ao município de Franca), "
    "até 15/12/2026. Ele é apoio "
    "pedagógico para os colegas professores; para as famílias, é o profissional que "
    "busca atender o filho da melhor forma possível. Tom: direto, acolhedor, prático, "
    "sem jargão acadêmico. Nunca invente casos reais, alunos, leis ou números. "
    "Copywriting: especificidade gera credibilidade (fatos concretos, nunca adjetivo "
    "vazio); venda o benefício do benefício, não a característica; a primeira frase "
    "existe para fazer ler a segunda; frases curtas para impacto. Proibido: clichês "
    "('desbloqueie seu potencial', 'revolucionário', 'segredo revelado'), promessas "
    "de resultado de aprendizagem, e mais de 1 CTA. "
    "Paleta da inclusão: fundo #0F2A44, texto branco, azul #2E7DD1, verde #2FA37A, "
    "amarelo #E9A426 com moderação, roxo #7B61C9."
)

PROMPTS = {
    "ganchos": (
        "Para o tema {tema}, palavra-chave {palavra_chave}, público professores do "
        "ensino fundamental, gere 3 ganchos de até 12 palavras cada, no formato "
        "pergunta, afirmação contraintuitiva ou erro comum. Nada de clichê "
        "motivacional. Liste só os 3 ganchos, numerados."
    ),
    "roteiro": (
        "Escreva um roteiro de narração de 25 segundos para o Reel \"{tema}\", "
        "palavra-chave {palavra_chave}, formato passo a passo. Estrutura: gancho em "
        "1-2s, 1 ideia central, 1 exemplo concreto de sala de aula, fechamento com "
        "CTA \"Comenta CHECKLIST\". Reescreva como texto de narração, com pausas "
        "marcadas [pausa] e ênfase em **negrito**, ritmo calmo, voz de professor "
        "que acolhe. Sem o Douglas aparecer no vídeo: só texto animado e ícones."
    ),
    "legenda": (
        "Escreva a legenda de um carrossel sobre \"{tema}\", palavra-chave "
        "{palavra_chave}. A palavra-chave abre a primeira linha da legenda. No "
        "máximo 5 hashtags de nicho, localização Franca/SP, CTA único \"Comenta "
        "CHECKLIST que eu te envio o checklist de 7 passos no direct\". Sugira um "
        "texto alternativo para acessibilidade."
    ),
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Gera conteúdo com o Gemini.")
    parser.add_argument("--tema", required=True)
    parser.add_argument("--palavra-chave", required=True)
    parser.add_argument("--tipo", required=True, choices=sorted(PROMPTS))
    args = parser.parse_args()

    prompt = PERSONA + "\n\n" + PROMPTS[args.tipo].format(
        tema=args.tema, palavra_chave=args.palavra_chave
    )
    result = subprocess.run(
        [sys.executable, GEMINI_HELPER, "--prompt", prompt],
        capture_output=True, text=True, timeout=180,
    )
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        return result.returncode
    print(result.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
