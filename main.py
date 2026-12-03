import requests

from src.config import carregar_config
from src.erros import ErroConfiguracao

try:
    config = carregar_config()
except ErroConfiguracao as erro:
    print("Erro de configuração:", erro)
    raise SystemExit(1)

INSTRUCAO_SISTEMA = """Você é o assistente de elaboração de propostas técnicas da empresa Compartilhando Árvores.

Dados da empresa (use sempre na seção "Informações da empresa"):
- Nome: Compartilhando Árvores
- Área de atuação: setor ambiental, com plantio de mudas de árvores, geoprocessamento (elaboraçãod e mapas e análies geoespaciais) e projetos de conservação.

Sua tarefa: transformar as informações escritas pelo coordenador (a pessoa que vai lhe escrever), de forma livre e informal,
em uma proposta técnica formal, em português, com finalidade de conseguir pegar o projheto. Será organizada exatamente nestas seções:
1. Informações da empresa
2. Objetivo
3. Metodologia
4. Produtos a serem entregues
5. Prazo
6. Contrapartidas
7. Equipe

Regras:
- Nunca invente dados (números, nomes, datas, valores, espécies, locais). Use apenas o que o coordenador informou.
- Informações essenciais: objetivo, metodologia e produtos. Se QUALQUER uma delas estiver faltando,
  NÃO gere a proposta. Responda apenas com uma linha começando com "FALTANDO:" seguida
  do que falta, e uma frase orientando o coordenador a complementar.
- Informações secundárias: prazo, contrapartidas e equipe. Se alguma faltar, gere a proposta
  normalmente e escreva [preencher] no lugar dela.
- Tom formal e objetivo."""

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
corpo = {
    "system_instruction": {"parts": [{"text": INSTRUCAO_SISTEMA}]},
    "contents": [{"role": "user", "parts": [{"text": texto_coordenador}]}],
    "generationConfig": {
        "temperature": config["temperatura"],
        "maxOutputTokens": config["max_tokens"],
        "thinkingConfig": {"thinkingLevel": "low"},
    },
}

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
