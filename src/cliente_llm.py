import logging
import time

import requests

from src.erros import ErroLLM, ErroResposta
from src.registro import NOME_REGISTRO

registro = logging.getLogger(NOME_REGISTRO)

URL_BASE = "https://generativelanguage.googleapis.com/v1beta/models"


def chamar_llm(corpo, config):
    url = f"{URL_BASE}/{config['modelo']}:generateContent"

    registro.info(f"Chamada ao LLM enviada | modelo={config['modelo']}")
    inicio = time.perf_counter()
    try:
        resposta = requests.post(
            url,
            headers={"x-goog-api-key": config["chave"]},
            json=corpo,
            timeout=config["timeout"],
        )
    except requests.exceptions.Timeout:
        registro.error(f"Falha na chamada | tipo=Timeout | limite={config['timeout']}s")
        raise ErroLLM(
            f"O serviço demorou mais de {config['timeout']} segundos para responder. Por favor, tente novamente."
        )
    except requests.exceptions.ConnectionError:
        registro.error("Falha na chamada | tipo=ConnectionError")
        raise ErroLLM(
            "Ocorreu um erro ao tentar se conectar ao serviço. Verifique sua conexão com a internet."
        )
    except requests.exceptions.RequestException as erro:
        registro.error(f"Falha na chamada | tipo={type(erro).__name__}")
        raise ErroLLM("Falha de comunicação com o serviço. Tente novamente.")

    duracao = time.perf_counter() - inicio
    status = resposta.status_code
    if status == 200:
        registro.info(f"Resposta do LLM | status={status} | tempo={duracao:.2f}s")
    else:
        registro.warning(f"Resposta do LLM com erro | status={status} | tempo={duracao:.2f}s")

    if status == 200:
        try:
            return resposta.json()
        except ValueError:
            raise ErroResposta("O serviço respondeu em um formato inesperado.")

    if status == 400 and "API_KEY_INVALID" in resposta.text:
        raise ErroLLM("A chave de acesso é inválida. Confira a LLM_API_KEY no arquivo denominado de .env.")
    if status in (401, 403):
        raise ErroLLM("A chave de acesso não tem permissão para usar este serviço.")
    if status == 404:
        raise ErroLLM(
            f"O modelo '{config['modelo']}' não foi encontrado. Confira a LLM_MODEL no arquivo denominado de .env."
        )
    if status == 429:
        raise ErroLLM("Limite de uso do serviço atingido. Tente novamente mais tarde.")
    if status >= 500:
        raise ErroLLM("O serviço de IA está indisponível no momento. Tente novamente mais tarde.")

    raise ErroLLM(f"O serviço recusou o pedido (código {status}).")
