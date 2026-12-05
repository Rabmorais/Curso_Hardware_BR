import logging

NOME_REGISTRO = "assistente"


def configurar_registro(arquivo="app.log"):
    logging.basicConfig(
        filename=arquivo,
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8",
    )
    return logging.getLogger(NOME_REGISTRO)
