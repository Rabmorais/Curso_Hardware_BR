import requests

from src.config import carregar_config
from src.erros import ErroConfiguracao
from src.prompt import montar_corpo

try:
    config = carregar_config()
except ErroConfiguracao as erro:
    print("Erro de configuração:", erro)
    raise SystemExit(1)

print("=== Assistente de Propostas Técnicas da empresa Compartilhando Árvores ===")
print()
print("Descreva a proposta com suas palavras. Inclua:")
print("  - Obrigatório: objetivo, metodologia e produtos a serem entregues")
print("  - Se tiver: prazo, contrapartidas e equipe")
print()
print("Pode escrever em várias linhas. Para terminar, deixe uma linha em branco e aperte Enter.")
print()

linhas = []
while True:
    linha = input()
    if linha == "":
        break
    linhas.append(linha)
texto_coordenador = "\n".join(linhas)

url = f"https://generativelanguage.googleapis.com/v1beta/models/{config['modelo']}:generateContent"
corpo = montar_corpo(texto_coordenador, config)

print("Gerando a proposta, aguarde...")
print()
resposta = requests.post(
    url,
    headers={"x-goog-api-key": config["chave"]},
    json=corpo,
    timeout=config["timeout"],
)

if resposta.status_code != 200:
    print("Erro ao chamar o LLM. Status HTTP:", resposta.status_code)
    raise SystemExit(1)

dados = resposta.json()
texto_gerado = dados["candidates"][0]["content"]["parts"][0]["text"]
print(texto_gerado)
