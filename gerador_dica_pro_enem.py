import json
import os
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from google import genai

API_KEY = os.environ.get("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("Defina a variável de ambiente GEMINI_API_KEY antes de executar.")

client = genai.Client(
    api_key=API_KEY,
    http_options={"api_version": "v1beta"},
)


def slugify(texto: str) -> str:
    limpo = re.sub(r"[^\w\s-]", "", texto.strip(), flags=re.UNICODE)
    return re.sub(r"[-\s]+", "_", limpo)


def inferir_area(materia: str) -> str:
    m = materia.lower()
    if any(k in m for k in ("mat", "geom", "estat", "álgebra", "algebra")):
        return "Matemática"
    if any(k in m for k in ("quím", "quim", "fís", "fis", "bio", "natureza")):
        return "Natureza"
    if any(k in m for k in ("hist", "geo", "filo", "socio", "humanas")):
        return "Humanas"
    return "Linguagens"


def chamar_api(prompt: str) -> str:
    for tentativa in range(1, 4):
        try:
            res = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt,
            )
            return res.text or ""
        except Exception as exc:
            print(f"[!] Oscilação de rede (Tentativa {tentativa}/3)... Reconectando em 2s.")
            time.sleep(2)
            if tentativa == 3:
                raise exc


def gerar_conteudos(materia: str, topico: str) -> tuple[str, str]:
    prompt_apostila = (
        "Regras de formatação matemática para e-book/PDF:\n"
        "- Nunca use $$ em volta de números isolados (ex.: escreva '8 operários', não '$$8$ operários').\n"
        "- Nunca misture cifrão de dinheiro (R$ ou $) com blocos LaTeX.\n"
        "- Prefira frações simples como (a/b) ou símbolos Unicode (×, ÷, ⇒, ≈) em vez de LaTeX complexo.\n"
        "\n"
                                                                  
        "Você é um professor especialista na marca 'Dica pro Enem'.\n"
        "Crie o conteúdo teórico para uma APOSTILA / E-BOOK em formato de leitura sobre:\n"
        f"Matéria: {materia}\n"
        f"Tópico: {topico}\n\n"
        "Estrutura da Apostila:\n"
        "1. TÍTULO E INTRODUÇÃO TEÓRICA\n"
        "2. CONCEITOS CHAVE (Explicação teórica em tópicos e parágrafos contínuos)\n"
        "3. EXEMPLOS PRÁTICOS APLICADOS AO ENEM\n"
        "4. DICA DE OURO DO INEP\n"
        "5. APLICAÇÃO PRÁTICA NA PROVA/REDAÇÃO\n"
        "IMPORTANTE: Não inclua instruções de vídeo, marcações de tempo ou falas de apresentador."
    )

    prompt_video = ( 
        "Você é o roteirista da marca 'Dica pro Enem'.\n"
        "Crie um ROTEIRO DE VÍDEO CURTO (60s) para Reels/TikTok sobre:\n"
        f"Matéria: {materia}\n"
        f"Tópico: {topico}\n\n"
        "Estrutura do Vídeo:\n"
        "1. GANCHO (0-5s)\n"
        "2. CONTEÚDO DIRETO EM 3 PONTOS (5-45s)\n"
        "3. DICA DE OURO (45-55s)\n"
        "4. CTA (55-60s)\n"
    )

    print(f"\n[+] Gerando materiais para {materia} - {topico}...")
    return chamar_api(prompt_apostila), chamar_api(prompt_video)


def atualizar_materiais_json(caminho_json: Path, novo_item: dict) -> None:
    if caminho_json.exists():
        with caminho_json.open("r", encoding="utf-8") as f:
            dados = json.load(f)
        if not isinstance(dados, list):
            dados = []
    else:
        dados = []

    # Substitui se já existir o mesmo título + matéria; caso contrário, insere no topo
    dados = [
        item for item in dados
        if not (
            item.get("titulo", "").lower() == novo_item["titulo"].lower()
            and item.get("materia", "").lower() == novo_item["materia"].lower()
        )
    ]
    dados.insert(0, novo_item)

    with caminho_json.open("w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

        GRADE_PACOTES = {
    "redacao": [
        ("Redação", "Estrutura dissertativo-argumentativa e Competências"),
        ("Redação", "Repertório sociocultural e projeto de texto"),
        ("Redação", "Proposta de intervenção e modelos comentados"),
    ],
    "portugues": [
        ("Português", "Interpretação textual, gêneros e figuras de linguagem"),
        ("Português", "Sintaxe, concordância, regência e crase"),
        ("Português", "Literatura brasileira e variação linguística"),
    ],
    "matematica": [
        ("Matemática", "Razão, proporção, porcentagem e matemática básica"),
        ("Matemática", "Funções, progressões e estatística/gráficos"),
        ("Matemática", "Geometria plana, espacial e análise combinatória"),
    ],
    "demais": [
        ("História", "Brasil Colônia, Império, República e História Contemporânea"),
        ("Geografia", "Cartografia, geopolítica, meio ambiente e urbanização"),
        ("Química", "Estequiometria, funções orgânicas, equilíbrio e eletroquímica"),
        ("Física", "Cinemática, dinâmica, energia, eletricidade e ondulatória"),
        ("Biologia", "Ecologia, citologia, genética, fisiologia e evolução"),
        ("Filosofia e Sociologia", "Cidadania, ética, movimentos sociais e autores do ENEM"),
    ],
} 

def compilar_apostila(nome_arquivo: Path, secoes: list[tuple[str, Path]]):
    partes = [f"# {nome_arquivo.stem.replace('_', ' ')}\n"]
    for titulo_secao, arq in secoes:
        if arq.exists():
            partes.append(f"\n\n---\n## {titulo_secao}\n\n")
            partes.append(arq.read_text(encoding="utf-8"))
    nome_arquivo.parent.mkdir(parents=True, exist_ok=True)
    nome_arquivo.write_text("".join(partes), encoding="utf-8")

    # ... logo após compilar_apostila(...)

    GRADE_PACOTES = {
    "redacao": [
        ("Redação", "Estrutura dissertativo-argumentativa e Competências"),
        ("Redação", "Repertório sociocultural e projeto de texto"),
        ("Redação", "Proposta de intervenção e modelos comentados"),
    ],
    "portugues": [
        ("Português", "Interpretação textual, géneros e figuras de linguagem"),
        ("Português", "Sintaxe, concordância, regência e crase"),
        ("Português", "Literatura brasileira e variação linguística"),
    ],
    "matematica": [
        ("Matemática", "Razão, proporção, porcentagem e matemática básica"),
        ("Matemática", "Funções, progressões e estatística/gráficos"),
        ("Matemática", "Geometria plana, espacial e análise combinatória"),
    ],
    "demais": [
        ("História", "Brasil Colônia, Império, República e História Contemporânea"),
        ("Geografia", "Cartografia, geopolítica, meio ambiente e urbanização"),
        ("Química", "Estequiometria, funções orgânicas, equilíbrio e eletroquímica"),
        ("Física", "Cinemática, dinâmica, energia, eletricidade e ondulatória"),
        ("Biologia", "Ecologia, citologia, genética, fisiologia e evolução"),
        ("Filosofia e Sociologia", "Cidadania, ética, movimentos sociais e autores do ENEM"),
    ],
}

def gerar_pacotes_completos(base_dir: Path = Path("gerados")) -> None:
    compilados = {
        "redacao": base_dir / "Apostila_Redacao_Completa.md",
        "portugues": base_dir / "Apostila_Portugues_Completa.md",
        "matematica": base_dir / "Apostila_Matematica_Completa.md",
    }

    todas_secoes: list[tuple[str, Path]] = []

    for chave, itens in GRADE_PACOTES.items():
        secoes_pacote: list[tuple[str, Path]] = []
        for idx, (materia, topico) in enumerate(itens, start=1):
            arq_topico = base_dir / chave / f"{idx:02d}_{slugify(topico)}.md"
            if not arq_topico.exists():
                apostila, _ = gerar_conteudos(materia, topico)
                arq_topico.parent.mkdir(parents=True, exist_ok=True)
                arq_topico.write_text(apostila, encoding="utf-8")
            secoes_pacote.append((f"{materia} — {topico}", arq_topico))

        if chave in compilados:
            compilar_apostila(compilados[chave], secoes_pacote)
        todas_secoes.extend(secoes_pacote)

    compilar_apostila(base_dir / "Apostila_Dica_Pro_ENEM_Completa.md", todas_secoes)

if __name__ == "__main__":
    modo = input("Digite 'lote' para gerar todos os pacotes ou Enter para 1 tópico: ").strip().lower()
    if modo == "lote":

        GRADE_PACOTES = {
    "redacao": [
        ("Redação", "Estrutura dissertativo-argumentativa e Competências"),
        ("Redação", "Repertório sociocultural e projeto de texto"),
        ("Redação", "Proposta de intervenção e modelos comentados"),
    ],
    "portugues": [
        ("Português", "Interpretação textual, géneros e figuras de linguagem"),
        ("Português", "Sintaxe, concordância, regência e crase"),
        ("Português", "Literatura brasileira e variação linguística"),
    ],
    "matematica": [
        ("Matemática", "Razão, proporção, porcentagem e matemática básica"),
        ("Matemática", "Funções, progressões e estatística/gráficos"),
        ("Matemática", "Geometria plana, espacial e análise combinatória"),
    ],
    "demais": [
        ("História", "Brasil Colônia, Império, República e História Contemporânea"),
        ("Geografia", "Cartografia, geopolítica, meio ambiente e urbanização"),
        ("Química", "Estequiometria, funções orgânicas, equilíbrio e eletroquímica"),
        ("Física", "Cinemática, dinâmica, energia, eletricidade e ondulatória"),
        ("Biologia", "Ecologia, citologia, genética, fisiologia e evolução"),
        ("Filosofia e Sociologia", "Cidadania, ética, movimentos sociais e autores do ENEM"),
    ],
}
        
        gerar_pacotes_completos()
    else:
        materia_input = input("Digite a Matéria (ex: Matemática, Química): ").strip()
        topico_input = input("Digite o Tópico (ex: Funções, Estequiometria): ").strip()
        apostila, video = gerar_conteudos(materia_input, topico_input)
        base_nome = f"{slugify(materia_input)}_{slugify(topico_input)}"
        Path(f"Apostila_{base_nome}.txt").write_text(apostila, encoding="utf-8")
        Path(f"Roteiro_Video_{base_nome}.txt").write_text(video, encoding="utf-8")