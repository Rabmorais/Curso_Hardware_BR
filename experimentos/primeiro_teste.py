import json
import os
import sys
import time
import requests
from dotenv import load_dotenv

load_dotenv()
chave = os.getenv("LLM_API_KEY")
modelo = os.getenv("LLM_MODEL", "gemini-3.1-flash-lite")

if not chave:
    print("LLM_API_KEY não encontrada")
    raise SystemExit(1)

temperatura = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3

url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"

corpo = {
       "system_instruction": {
        "parts": [{"text": "Você é um assistente que escreve em português, de forma curta e formal."}]
    },
       "contents": [
        {"role": "user", "parts": [{"text": "Escreva uma frase apresentando uma empresa de plantio de árvores."}]}
    ],
    "generationConfig": {
        "temperature": temperatura,
        "maxOutputTokens": 1024,
        "thinkingConfig": {"thinkingLevel": "low"},
    },
}

inicio = time.perf_counter()
resposta = requests.post(
    url,
    headers={"x-goog-api-key": chave},
    json=corpo,
    timeout=30,
)
duracao = time.perf_counter() - inicio

print("Status HTTP:", resposta.status_code)
print(f"Tempo de resposta: {duracao:.2f} s")
print("Temperatura usada:", temperatura)
print()
print("JSON")
print(json.dumps(resposta.json(), indent=2, ensure_ascii=False))

if resposta.status_code == 200:
    dados = resposta.json()
    print()
    print("SÓ O TEXTO")
    print(dados["candidates"][0]["content"]["parts"][0]["text"])
    print("Motivo de término:", dados["candidates"][0].get("finishReason"))
