import os

from dotenv import load_dotenv

from src.erros import ErroConfiguracao


def ler_numero(nome, padrao, tipo, minimo, maximo):
    valor = os.getenv(nome, "").strip()
    if not valor:
        return padrao

    try:
        numero = tipo(valor)
    except ValueError:
        raise ErroConfiguracao(f"O valor de {nome} no .env ('{valor}') não é um número válido.")

    if numero < minimo or numero > maximo:
        raise ErroConfiguracao(f"O valor de {nome} no .env deve estar entre {minimo} e {maximo}.")

    return numero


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
        "temperatura": ler_numero("LLM_TEMPERATURE", 0.3, float, 0, 2),
        "max_tokens": ler_numero("LLM_MAX_TOKENS", 4096, int, 1, 65536),
        "timeout": ler_numero("LLM_TIMEOUT", 30, float, 0.01, 300),
    }
