import os

from dotenv import load_dotenv

from src.erros import ErroConfiguracao


def carregar_config():
    load_dotenv()

    chave = os.getenv("LLM_API_KEY", "").strip()
    if not chave or chave == "sua_chave_de_api_aqui":
        raise ErroConfiguracao(
            "A chave de acesso ao Gemini (LLM_API_KEY) não foi configurada. "
            "Copie o arquivo .env.example para .env e coloque a sua chave nele."
        )

    return {
        "chave": chave,
        "modelo": os.getenv("LLM_MODEL", "gemini-3.1-flash-lite").strip(),
        "temperatura": 0.3,
        "max_tokens": 4096,
        "timeout": 30,
    }
