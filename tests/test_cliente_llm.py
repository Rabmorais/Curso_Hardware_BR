from unittest.mock import Mock

import pytest
import requests

from src.cliente_llm import chamar_llm
from src.erros import ErroLLM, ErroResposta

CONFIG = {"chave": "chave-falsa-de-teste", "modelo": "modelo-de-teste", "timeout": 30}
CORPO = {"contents": []}


def resposta_http_falsa(status, json_devolvido=None, texto=""):
    resposta = Mock()
    resposta.status_code = status
    resposta.json.return_value = json_devolvido
    resposta.text = texto
    return resposta


def test_chamada_com_sucesso_devolve_o_json(monkeypatch):
    dados = {"candidates": [{"content": {"parts": [{"text": "Proposta"}]}}]}
    duble = Mock(return_value=resposta_http_falsa(200, dados))
    monkeypatch.setattr("src.cliente_llm.requests.post", duble)

    assert chamar_llm(CORPO, CONFIG) == dados


def test_chave_vai_no_cabecalho_e_nao_na_url(monkeypatch):
    duble = Mock(return_value=resposta_http_falsa(200, {}))
    monkeypatch.setattr("src.cliente_llm.requests.post", duble)

    chamar_llm(CORPO, CONFIG)

    url_usada = duble.call_args.args[0]
    cabecalhos = duble.call_args.kwargs["headers"]
    assert cabecalhos["x-goog-api-key"] == "chave-falsa-de-teste"
    assert "chave-falsa-de-teste" not in url_usada


@pytest.mark.parametrize(
    "status, texto_esperado",
    [
        (401, "permissão"),
        (403, "permissão"),
        (404, "não foi encontrado"),
        (429, "Limite de uso"),
        (500, "indisponível"),
        (503, "indisponível"),
        (418, "código 418"),
    ],
)
def test_status_de_erro_gera_mensagem_especifica(monkeypatch, status, texto_esperado):
    duble = Mock(return_value=resposta_http_falsa(status))
    monkeypatch.setattr("src.cliente_llm.requests.post", duble)

    with pytest.raises(ErroLLM, match=texto_esperado):
        chamar_llm(CORPO, CONFIG)


def test_chave_invalida_com_status_400(monkeypatch):
    duble = Mock(return_value=resposta_http_falsa(400, texto='{"reason": "API_KEY_INVALID"}'))
    monkeypatch.setattr("src.cliente_llm.requests.post", duble)

    with pytest.raises(ErroLLM, match="inválida"):
        chamar_llm(CORPO, CONFIG)


def test_timeout_gera_mensagem_de_demora(monkeypatch):
    duble = Mock(side_effect=requests.exceptions.Timeout())
    monkeypatch.setattr("src.cliente_llm.requests.post", duble)

    with pytest.raises(ErroLLM, match="demorou"):
        chamar_llm(CORPO, CONFIG)


def test_sem_internet_gera_mensagem_de_conexao(monkeypatch):
    duble = Mock(side_effect=requests.exceptions.ConnectionError())
    monkeypatch.setattr("src.cliente_llm.requests.post", duble)

    with pytest.raises(ErroLLM, match="conectar"):
        chamar_llm(CORPO, CONFIG)


def test_resposta_que_nao_e_json_gera_erro_de_resposta(monkeypatch):
    resposta = resposta_http_falsa(200)
    resposta.json.side_effect = ValueError()
    monkeypatch.setattr("src.cliente_llm.requests.post", Mock(return_value=resposta))

    with pytest.raises(ErroResposta, match="formato inesperado"):
        chamar_llm(CORPO, CONFIG)
