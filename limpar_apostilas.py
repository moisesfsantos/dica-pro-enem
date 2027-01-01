import re
from pathlib import Path

BASE_DIR = Path("gerados")
OUT_DIR = BASE_DIR / "limpos"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def limpar_latex_para_ebook(texto: str) -> str:
    # Corrige $$ duplicados em torno de números/expressões curtas (ex.: $$8$ -> 8)
    texto = re.sub(r"\$\$([^$\n]{1,30})\$\$", r"\1", texto)

    # Remove cifrões soltos colados a números fora de fórmulas óbvias
    texto = re.sub(r"(?<!\w)\$(\d)", r"\1", texto)

    # Troca comandos comuns de LaTeX por símbolos legíveis
    substituicoes = {
        r"\\times": "×",
        r"\\cdot": "·",
        r"\\Rightarrow": "⇒",
        r"\\rightarrow": "→",
        r"\\approx": "≈",
        r"\\neq": "≠",
        r"\\le": "≤",
        r"\\ge": "≥",
        r"\\div": "÷",
    }
    for padrao, subst in substituicoes.items():
        texto = re.sub(padrao, subst, texto)

    # Extrai o conteúdo de \text{...} ou \mathrm{...}
    texto = re.sub(r"\\(?:text|mathrm)\{([^{}]+)\}", r"\1", texto)

    # Simplifica \frac{a}{b} em (a/b) para leitura em e-book/PDF
    for _ in range(3):
        texto = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"(\1/\2)", texto)

    # Remove $ simples residuais em volta de tokens curtos
    texto = re.sub(r"\$([^$\n]{1,60})\$", r"\1", texto)

    # Limpa chaves e espaços extras deixados por expressões mistas
    texto = texto.replace("{", "").replace("}", "")
    texto = re.sub(r"[ \t]{2,}", " ", texto)
    return texto


def main() -> None:
    arquivos = list(BASE_DIR.glob("Apostila_*.md"))
    if not arquivos:
        print("Nenhum arquivo Apostila_*.md encontrado em gerados/.")
        return

    for arq in arquivos:
        conteudo = arq.read_text(encoding="utf-8")
        limpo = limpar_latex_para_ebook(conteudo)
        destino = OUT_DIR / arq.name
        destino.write_text(limpo, encoding="utf-8")
        print(f"[OK] Gerado: {destino}")


if __name__ == "__main__":
    main()