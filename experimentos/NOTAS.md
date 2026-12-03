# Anotações dos testes

Registro do que foi testado durante a realização desse projeto.

Os scripts desta pasta são testes, não fazendo parte do documento final.

| Script | Para que serve |
|---|---|
| `listar_modelos.py` | Testa se a chave funciona e lista os modelos que geram texto |
| `primeiro_teste.py` | Primeira chamada de geração de texto; mostra o JSON completo da resposta |

---

## Falha — Modelo `gemini-2.5-flash` indisponível (404)

**Data:** 01/12/2026

**O que aconteceu:** ao rodar `python experimentos/primeiro_teste.py 0.2` com `LLM_MODEL=gemini-2.5-flash`, a API respondeu:

- Status HTTP: `404` (`NOT_FOUND`)
- Mensagem (resumo): o modelo `gemini-2.5-flash` não está mais disponível para novos usuários; a recomendação é usar `gemini-3.8-flash`.

**Como foi tratado:** troca do modelo para `gemini-3.8-flash` no `.env` e no `.env.example`.

---

## Falha — Demora na resposta com o `gemini-3.8-flash` (timeout)

**Data:** 02/12/2026

Depois de trocar para o 3.8, rodei o `primeiro_teste.py` duas vezes e nas duas o programa ficou esperando e parou depois de 30 segundos, mostrando um erro enorme no terminal. A última linha do erro dizia `requests.exceptions.ReadTimeout`, ou seja, o Google recebeu o pedido mas não respondeu a tempo. A lista de modelos (`listar_modelos.py`) funcionava normal, então a internet e a chave estavam ok.

Mudei uma configuração do pedido (thinkingLevel low) e aumentei o tempo de espera pra 90 segundos. Ai o Google passou a responder rapido, mas com erro 503, dizendo que o modelo 3.8 estava com muita procura e pra tentar mais tarde. Tentei 3 vezes e deu o mesmo erro.

Então troquei no .env para o modelo gemini-3.1-flash-lite, que é mais leve. Deu certo, vou usar esse modelo.

---

## Teste de temperatura

Data: 02/12/2026

Rodei o primeiro_teste.py 3 vezes com temperatura 0.2 e 3 vezes com 1.5, com a mesma pergunta.

Com 0.2 as frases sairam bem parecidas, quase sempre começando com "Somos uma empresa dedicada ao reflorestamento". Numa delas o modelo escreveu "A [Nome da Empresa]", porque ele não sabia o nome da empresa, então na aplicação tenho que colocar os dados da empresa na instrução de sistema.

Com 1.5 cada frase saiu de um jeito diferente, mais compridas, e o modelo colocou coisas que eu não pedi, tipo "espécies nativas" e "recuperação de áreas degradadas". Numa proposta isso é ruim porque ele pode inventar informação.

O tempo de resposta foi parecido nas duas, entre 1 e 2 segundos.

Decidi usar temperatura 0.3 e timeout de 30 segundos.

---

## Falha — Mudei a instrução e o teste sem metodologia parou de funcionar

Data: 02/12/2026

Na instrução de sistema coloquei regras novas pra ele não escrever "Aqui está a proposta...", não corrigir os nomes (ele tinha trocado Jairo Gome por Jairo Gomes) e não inventar etapas. No teste completo melhorou tudo, começou direto na seção 1 e escreveu Jairo Gome certo.

Mas no teste sem metodologia, que antes respondia "FALTANDO: Metodologia", ele passou a gerar a proposta e inventou uma metodologia ("plantio das mudas nas áreas selecionadas, seguido pelo monitoramento contínuo"). Ele tirou isso do relatório de acompanhamento que eu tinha escrito.

Pra tentar arrumar, coloquei na instrução que a verificação das informações essenciais é o primeiro passo, antes de escrever, e expliquei o que conta como metodologia (como o trabalho vai ser feito) e o que não conta (só dizer que vai ter plantio ou relatório).

Data: 03/12/2026

Mais um ajuste no prompt. Durante os teste do p0-intermediário, para testar mensagens de erros, testou com informações faltando as informações de contrapartida e equipe. A ideia era que gerasse e apontasse que está faltando com [preencher], porém, ele apontou faltando essas informações como se fossem essenciais e não gerou. Ai ajustou o prompt, apontando que essas nunca gera, o "FALTANDO".