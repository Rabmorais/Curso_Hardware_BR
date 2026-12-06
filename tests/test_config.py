import pytest

from src.config import carregar_config
from src.erros import ErroConfiguracao

VARIAVEIS = ["LLM_API_KEY", "LLM_MODEL", "LLM_TEMPERATURE", "LLM_MAX_TOKENS", "LLM_TIMEOUT"]


@pytest.fixture
def ambiente_limpo(monkeypatch):
    monkeypatch.setattr("src.config.load_dotenv", lambda: None)
    for nome in VARIAVEIS:
        monkeypatch.delenv(nome, raising=False)
    return monkeypatch


def test_chave_ausente_gera_erro_de_configuracao(ambiente_limpo):
    with pytest.raises(ErroConfiguracao, match="LLM_API_KEY"):
        carregar_config()


def test_chave_com_valor_de_exemplo_gera_erro(ambiente_limpo):
    ambiente_limpo.setenv("LLM_API_KEY", "sua_chave_de_api_aqui")
    with pytest.raises(ErroConfiguracao):
        carregar_config()


def test_usa_valores_padrao_quando_nao_configurados(ambiente_limpo):
    ambiente_limpo.setenv("LLM_API_KEY", "chave-falsa-de-teste")
    config = carregar_config()
    assert config["modelo"] == "gemini-3.1-flash-lite"
    assert config["temperatura"] == 0.3
    assert config["max_tokens"] == 4096
    assert config["timeout"] == 30


def test_parametros_do_ambiente(ambiente_limpo):
    ambiente_limpo.setenv("LLM_API_KEY", "chave-falsa-de-teste")
    ambiente_limpo.setenv("LLM_TEMPERATURE", "0.5")
    ambiente_limpo.setenv("LLM_MAX_TOKENS", "2000")
    ambiente_limpo.setenv("LLM_TIMEOUT", "15")
    config = carregar_config()
    assert config["temperatura"] == 0.5
    assert config["max_tokens"] == 2000
    assert config["timeout"] == 15


def test_temperatura_que_nao_e_numero_gera_erro(ambiente_limpo):
    ambiente_limpo.setenv("LLM_API_KEY", "chave-falsa-de-teste")
    ambiente_limpo.setenv("LLM_TEMPERATURE", "abc")
    with pytest.raises(ErroConfiguracao, match="não é um número válido"):
        carregar_config()


def test_timeout_fora_da_faixa_gera_erro(ambiente_limpo):
    ambiente_limpo.setenv("LLM_API_KEY", "chave-falsa-de-teste")
    ambiente_limpo.setenv("LLM_TIMEOUT", "-5")
    with pytest.raises(ErroConfiguracao, match="deve estar entre"):
        carregar_config()
