from src.erros import ErroEntrada, ErroResposta

TAMANHO_MINIMO_ENTRADA = 20


def validar_entrada(texto):
    if not texto.strip():
        raise ErroEntrada("O texto está vazio. Descreva a proposta antes de enviar.")
    if len(texto.strip()) < TAMANHO_MINIMO_ENTRADA:
        raise ErroEntrada(
            "O texto está curto demais. Descreva pelo menos o objetivo, a metodologia e os produtos."
        )


def extrair_texto(dados):
    try:
        candidato = dados["candidates"][0]
        texto = candidato["content"]["parts"][0]["text"]
    except (KeyError, IndexError, TypeError):
        raise ErroResposta("O serviço respondeu em um formato inesperado. Tente novamente.")

    if not texto.strip():
        raise ErroResposta("O serviço devolveu uma resposta vazia. Tente novamente.")

    cortada = candidato.get("finishReason") == "MAX_TOKENS"
    return texto.strip(), cortada


def falta_informacao_essencial(texto):
    return texto.startswith("FALTANDO:")
