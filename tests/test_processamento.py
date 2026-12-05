import pytest

from src.erros import ErroEntrada, ErroResposta
from src.processamento import extrair_texto, falta_informacao_essencial, validar_entrada


def resposta_falsa(texto, motivo="STOP"):
    return {
        "candidates": [{"content": {"parts": [{"text": texto}]}, "finishReason": motivo}],
        "usageMetadata": {"candidatesTokenCount": 10, "thoughtsTokenCount": 5},
    }


def test_entrada_vazia_e_recusada():
    with pytest.raises(ErroEntrada, match="vazio"):
        validar_entrada("")


def test_entrada_so_com_espacos_e_recusada():
    with pytest.raises(ErroEntrada, match="vazio"):
        validar_entrada("   \n   ")


def test_entrada_curta_e_recusada():
    with pytest.raises(ErroEntrada, match="curto demais"):
        validar_entrada("plantio")


def test_entrada_valida_e_aceita():
    validar_entrada("Objetivo: plantar 300 mudas. Metodologia: covas manuais. Produto: relatório.")


def test_extrai_texto_de_resposta_valida():
    texto, cortada = extrair_texto(resposta_falsa("1. Informações da empresa"))
    assert texto == "1. Informações da empresa"
    assert cortada is False


def test_detecta_resposta_cortada_por_limite_de_tokens():
    texto, cortada = extrair_texto(resposta_falsa("1. Informações da", motivo="MAX_TOKENS"))
    assert cortada is True


def test_resposta_sem_o_campo_esperado_gera_erro():
    with pytest.raises(ErroResposta, match="formato inesperado"):
        extrair_texto({"outra_coisa": 123})


def test_resposta_com_lista_de_candidatos_vazia_gera_erro():
    with pytest.raises(ErroResposta, match="formato inesperado"):
        extrair_texto({"candidates": []})


def test_resposta_com_texto_vazio_gera_erro():
    with pytest.raises(ErroResposta, match="vazia"):
        extrair_texto(resposta_falsa("   "))


def test_reconhece_falta_de_informacao_essencial():
    assert falta_informacao_essencial("FALTANDO: Metodologia. Descreva como...") is True


def test_proposta_normal_nao_e_falta_de_informacao():
    assert falta_informacao_essencial("1. Informações da empresa") is False
