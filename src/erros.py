class ErroAplicacao(Exception):
    pass


class ErroConfiguracao(ErroAplicacao):
    pass


class ErroEntrada(ErroAplicacao):
    pass


class ErroLLM(ErroAplicacao):
    pass


class ErroResposta(ErroAplicacao):
    pass
