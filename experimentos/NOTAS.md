# Anotações dos testes

Registro do que foi testado durante a realização desse projeto.

Os scripts desta pasta são testes, não fazendo parte do documento final.

| Script | Para que serve |
|---|---|
| `listar_modelos.py` | Testa se a chave funciona e lista os modelos que geram texto |
| `primeiro_teste.py` | Primeira chamada de geração de texto; mostra o JSON completo da resposta |

---

## Falha 1 — Modelo `gemini-2.5-flash` indisponível (404)

**Data:** 01/12/2026

**O que aconteceu:** ao rodar `python experimentos/primeiro_teste.py 0.2` com `LLM_MODEL=gemini-2.5-flash`, a API respondeu:

- Status HTTP: `404` (`NOT_FOUND`)
- Mensagem (resumo): o modelo `gemini-2.5-flash` não está mais disponível para novos usuários; a recomendação é usar `gemini-3.8-flash`.

**Como foi tratado:** troca do modelo para `gemini-3.8-flash` no `.env` e no `.env.example`.


