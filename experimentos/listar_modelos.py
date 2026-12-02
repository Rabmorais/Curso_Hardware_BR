import os
import requests
from dotenv import load_dotenv

load_dotenv()
chave = os.getenv("LLM_API_KEY")

if not chave:
    print("LLM_API_KEY não encontrada")
    raise SystemExit(1)

url = "https://generativelanguage.googleapis.com/v1beta/models"
resposta = requests.get(
    url,
    headers={"x-goog-api-key": chave},
    params={"pageSize": 1000},
    timeout=30,
)

print("Status HTTP:", resposta.status_code)
if resposta.status_code != 200:
    print(resposta.text)
    raise SystemExit(1)

for modelo in resposta.json().get("models", []):
    if "generateContent" in modelo.get("supportedGenerationMethods", []):
        print(modelo["name"], "| limite de tokens de saída:", modelo.get("outputTokenLimit"))
