from src.cliente_llm import chamar_llm
from src.config import carregar_config
from src.erros import ErroConfiguracao, ErroEntrada, ErroLLM, ErroResposta
from src.processamento import extrair_texto, falta_informacao_essencial, validar_entrada
from src.prompt import montar_corpo
from src.registro import configurar_registro

registro = configurar_registro()
registro.info("Início da execução")

try:
    config = carregar_config()
except ErroConfiguracao as erro:
    registro.error(f"ErroConfiguracao | {erro}")
    print("Erro de configuração:", erro)
    raise SystemExit(1)

registro.info(
    f"Configuração carregada | modelo={config['modelo']} | temperatura={config['temperatura']} "
    f"| max_tokens={config['max_tokens']} | timeout={config['timeout']}"
)

print("=== Assistente de Propostas Técnicas da empresa Compartilhando Árvores ===")
print()
print("Descreva a proposta com suas palavras. Inclua:")
print("  - Obrigatório: objetivo, metodologia e produtos a serem entregues")
print("  - Se tiver: prazo, contrapartidas e equipe")
print()
print("Pode escrever em várias linhas. Para terminar, deixe uma linha em branco e aperte Enter.")
print()

while True:
    linhas = []
    while True:
        linha = input()
        if linha == "":
            break
        linhas.append(linha)
    texto_coordenador = "\n".join(linhas)

    try:
        validar_entrada(texto_coordenador)
        break
    except ErroEntrada as erro:
        registro.warning(f"Entrada recusada | caracteres={len(texto_coordenador.strip())}")
        print("Atenção:", erro)
        print()

registro.info(f"Entrada recebida | caracteres={len(texto_coordenador)}")
corpo = montar_corpo(texto_coordenador, config)

print("Gerando a proposta, aguarde...")
print()
try:
    dados = chamar_llm(corpo, config)
    texto_gerado, cortada = extrair_texto(dados)
except (ErroLLM, ErroResposta) as erro:
    registro.error(f"{type(erro).__name__} | {erro}")
    print("Erro:", erro)
    raise SystemExit(1)

if falta_informacao_essencial(texto_gerado):
    registro.info("Resultado | proposta não gerada: falta informação essencial")
    print("A proposta não foi gerada porque faltam informações essenciais.")
    print()
    print(texto_gerado)
else:
    if cortada:
        registro.warning("Resultado | proposta gerada, mas cortada pelo limite de tokens")
    else:
        registro.info("Resultado | proposta gerada")
    print(texto_gerado)
    if cortada:
        print()
        print("Atenção: a resposta atingiu o limite de tamanho e pode estar incompleta.")
