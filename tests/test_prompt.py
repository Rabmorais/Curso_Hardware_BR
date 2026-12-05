from src.prompt import INSTRUCAO_SISTEMA, montar_corpo

CONFIG = {"temperatura": 0.3, "max_tokens": 4096}


def test_pedido_inclui_a_instrucao_de_sistema():
    corpo = montar_corpo("texto do coordenador", CONFIG)
    assert corpo["system_instruction"]["parts"][0]["text"] == INSTRUCAO_SISTEMA


def test_pedido_inclui_o_texto_do_coordenador_como_usuario():
    corpo = montar_corpo("Plantio de 300 mudas em Pinheiros", CONFIG)
    mensagem = corpo["contents"][0]
    assert mensagem["role"] == "user"
    assert mensagem["parts"][0]["text"] == "Plantio de 300 mudas em Pinheiros"


def test_pedido_usa_os_parametros_da_configuracao():
    corpo = montar_corpo("texto", {"temperatura": 0.7, "max_tokens": 1000})
    assert corpo["generationConfig"]["temperature"] == 0.7
    assert corpo["generationConfig"]["maxOutputTokens"] == 1000


def test_instrucao_tem_as_regras_principais():
    assert "Compartilhando Árvores" in INSTRUCAO_SISTEMA
    assert "FALTANDO:" in INSTRUCAO_SISTEMA
    assert "[preencher]" in INSTRUCAO_SISTEMA
