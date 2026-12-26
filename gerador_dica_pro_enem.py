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


if __name__ == "__main__":
    print("=== GERADOR DE CONTEÚDO DUPLO - DICA PRO ENEM ===")
    materia_input = input("Digite a Matéria (ex: Matemática, Química): ").strip()
    topico_input = input("Digite o Tópico (ex: Funções, Estequiometria): ").strip()

    try:
        apostila, video = gerar_conteudos(materia_input, topico_input)

        base_nome = f"{slugify(materia_input)}_{slugify(topico_input)}"
        nome_apostila = Path(f"Apostila_{base_nome}.txt")
        nome_video = Path(f"Roteiro_Video_{base_nome}.txt")
        caminho_json = Path("materiais.json")

        nome_apostila.write_text(apostila, encoding="utf-8")
        nome_video.write_text(video, encoding="utf-8")

        resumo = next(
            (linha.strip(" -•*") for linha in apostila.splitlines() if linha.strip()),
            f"Resumo teórico e revisão de {topico_input}.",
        )[:140]

        novo_item = {
            "id": base_nome.lower(),
            "area": inferir_area(materia_input),
            "materia": materia_input,
            "titulo": topico_input,
            "resumo": resumo,
            "apostila": apostila,
            "roteiro": video,
            "atualizado_em": datetime.now(timezone.utc).isoformat(),
        }
        atualizar_materiais_json(caminho_json, novo_item)

        print("\n" + "=" * 50)
        print(f"[✓] Apostila criada para o Canva: {nome_apostila}")
        print(f"[✓] Roteiro criado para o CapCut: {nome_video}")
        print(f"[✓] Catálogo atualizado para o site: {caminho_json}")
        print("=" * 50)
    except Exception:
        print("\n[X] Falha ao gerar o conteúdo. Verifique sua chave, conexão e tente novamente.")