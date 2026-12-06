# Relatório de Execução do P0

**Projeto:** Assistente de Propostas Técnicas da empresa Compartilhando Árvores

**Repositório:** https://github.com/Rabmorais/Curso_Hardware_BR

**Vídeo final do P0** https://youtu.be/F0XcQaEtvBU

**Vídeo seguindo os passos do readme numa pasta limpa:** https://youtu.be/wQk83cQLBKU

---

## 1. Resumo

Essa aplicação visa a elaboração de uma proposta técnica organizada em sete seções, sendo elas: informação da empresa, objetivo da proposta, metodologia, produtos, prazos, contrapartidas e equipe. Ela recebe, no terminal, um texto escrito de forma informal (informal seria como se pegasse as informações jogasse para uma chatbox comum) e retorna o texto da proposta. Esse texto é gerado pelo modelo `gemini-3.1-flash-lite`.

- Quando faltam informações definidas como **essenciais** (objetivo, metodologia ou produtos), a proposta não é gerada e a aplicação mostra o que falta.
- Quando faltam informações definidas como **secundárias** (prazo, contrapartidas ou equipe), a proposta é gerada com uma marcação `[preencher]` no lugar.

---

## 2. Evolução por nível

| Nível | Tag | O que foi feito |
|---|---|---|
| Básico | `p0-basico` | Aqui foi feito a escolha do modelo baseado nos modelos disponíveis pelo Gemini e testes para ver qual estaria disponível para o uso desse projeto. Também, nessa etapa, foram feito testes de temperatura. Foi criado um arquivo `main.py` único que lê o texto, chama o Gemini com a instrução de sistema e mostra a proposta. Testes com proposta completa, sem informação secundária e sem informação essencial. |
| Intermediário | `p0-intermediario` | Nessa etapa, o `main.py` foi separado em alguns scripts: `config.py`, `prompt.py`, `cliente_llm.py`, `processamento.py`, `erros.py`. O objetivo era conseguir separar algumas funções, como a de erros, para criar erros próprios e mensagens claras para o usuário, como os erros de chave ausente ou inválida, modelo inexistente, sem internet, timeout, limite de uso, serviço fora, resposta vazia, cortada ou em formato inesperado. Também foi feito para fazer a validação da entrada antes de chamar a API, checando se tem texto, se está dentro do que é definido e só assim chamar a API. Integração na `main` pelo Pull Request #1 (branch `desenvolvimento`). |
| Avançado | `p0-avancado` | Na etapa avançada, foi feito a definição dos parâmetros: modelo, temperatura, limite de tokens e timeout, no `.env`, com valor padrão e validação, sem mexer no código. Foi criado a parte de registros de execução, salvando os registros num arquivo `app.log` sem a chave e sem o texto do coordenador. Também, nessa parte, foram realizados 34 testes automáticos com pytest, sem chamar a API. Foi defenido alguns parâmtros, como as versões das bibliotecas fixadas no `requirements.txt`. Por fim, foi feito um teste da instalação em uma pasta limpa, seguindo só o README, conforme o vídeo citado no início desse relaório. |

---

## 3. Decisões técnicas

| Decisão | Alternativa considerada | Justificativa |
|---|---|---|
| Usar o modelo `gemini-3.1-flash-lite` | `gemini-2.5-flash` e `gemini-3.8-flash` | O 2.5 respondeu 404 (indisponível para novos usuários). O 3.8 deu timeout e depois 503 três vezes seguidas. O 3.1-flash-lite respondeu entre 1 e 2 segundos, no plano gratuito. |
| Temperatura 0.3 | 0.2 ou 1.5 (testadas) | Com 0.2 as respostas saíram quase iguais. Com 1.5 o modelo acrescentou informações que não foram pedidas, o que é ruim numa proposta. O 0.3 mantém o padrão e ainda permite adaptar o texto. |
| Conferir as informações essenciais em duas camadas, no código/script e no LLM | Só o código ou só o LLM | O código barra texto vazio ou curto demais sem gastar uma chamada. O LLM confere o conteúdo, porque a metodologia pode ser descrita sem usar a palavra "metodologia", e só o código não entenderia isso. |

---

## 4. Testes

### 4.1 Testes reais (executando a aplicação com o Gemini)

| Teste | Como foi provocado | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Proposta completa | Texto com todas as informações | Proposta nas 7 seções | OK |
| Sem equipe e contrapartidas | Texto sem essas duas informações | Proposta com `[preencher]` | OK, depois do ajuste no prompt |
| Sem metodologia | Texto sem a descrição de como será feito | `FALTANDO: Metodologia` | OK, depois do ajuste no prompt  |
| Entrada vazia | Enter sem digitar nada | Aviso e novo pedido | OK |
| Entrada curta | Digitar só "plantio" | Aviso e novo pedido | OK |
| Credencial ausente | Linha da chave comentada no `.env` | Erro de configuração | OK |
| Credencial inválida | Uma letra da chave trocada | Mensagem de chave inválida | Parcial: o Gemini respondeu 401/403, e a mensagem mostrada foi "sem permissão" |
| Modelo inexistente | `LLM_MODEL` com nome inventado | Modelo não encontrado | OK |
| Sem internet | Wi-Fi desligado | Falha de conexão | OK |
| Timeout | Timeout de 0.01 s | Mensagem de demora | OK |
| Resposta cortada | Limite de 300 tokens | Texto e aviso de incompleta | OK  |
| Resposta vazia | `LLM_MAX_TOKENS=2` | Mensagem de resposta vazia | OK |
| Parâmetro inválido | `LLM_TEMPERATURE=abc` e valores fora da faixa | Erro de configuração | OK |
| Registros sem dados sensíveis | `grep -c` no `app.log` procurando a chave e um nome do texto | 0 ocorrências | OK |

### 4.2 Testes automáticos (pytest)

| Arquivo | Quantidade | O que testa |
|---|---|---|
| `tests/test_processamento.py` | 11 | Validação da entrada, extração do texto, resposta cortada, vazia ou fora do formato, detecção de `FALTANDO:` |
| `tests/test_prompt.py` | 4 | Montagem do pedido: instrução de sistema, texto do usuário, parâmetros |
| `tests/test_config.py` | 6 | Chave ausente, valores padrão, leitura do `.env`, valores inválidos |
| `tests/test_cliente_llm.py` | 13 | Sucesso, chave no cabeçalho (não na URL), status 400/401/403/404/429/500/503/418, timeout, sem internet, resposta que não é JSON |

**Resultado:** Todos os 34 testes passaram, com Wi-Fi e sem Wi-Fi (foi testado ao menos 2x com wifi e sem wifi). O teste sem o wifi serviu para confirmar que não estava de fato chamando a API.

### 4.3 Teste em ambiente limpo

O repositório foi clonado numa pasta nova criada apenas para o teste e instalado seguindo README: ambiente virtual, dependências, `.env`, execução e testes. A tela foi gravada (link: https://youtu.be/wQk83cQLBKU).

| Passo | Resultado |
|---|---|
| Clonar, criar a venv, instalar as dependências | OK |
| Criar o `.env` com `cp .env.example .env` | Funcionou, mas o arquivo não aparecia no `ls`, porque arquivos que começam com ponto são ocultos no Linux. **Correção:** aviso no README para usar `ls -a` ou Ctrl+H. |
| Rodar o `main.py` | OK |
| Rodar o pytest | Na primeira vez, "0 testes", porque o `git clone` baixa a `main`, que ainda não tinha o p0-avançado. Depois de `git switch avançado`, 34 passaram. Depois do merge do Avançado na `main`, o clone padrão já traz os testes --> O vídeo de teste vai até o modelo funcionar, os testes não funcionaram no momento da gravação do vídeo, porém foi feito o switch e deu certo, mas sem comprovação no vídeo. |

---

## 5. Falhas e limitações

**Falhas encontradas durante o desenvolvimento:**

1. **Modelo indisponível (404):** o `gemini-2.5-flash` não está mais disponível para novos usuários. **Solução:** troca de modelo.
2. **Timeout e 503 no `gemini-3.8-flash`:** primeiro, o modelo não respondia em 30 s. Depois de ajustar o `thinkingLevel` para `low`, passou a responder 503 (alta demanda). **Solução:** migração para o `gemini-3.1-flash-lite`.
3. **Efeito colateral no prompt (1):** as regras para não escrever introdução e não corrigir nomes fizeram o teste sem metodologia gerar a proposta, inventando uma metodologia. **Solução:** a verificação das informações essenciais passou a ser o "primeiro passo", com a definição do que conta como metodologia.
4. **Efeito colateral no prompt (2):** depois desse reforço, a falta de equipe e de contrapartidas passou a gerar `FALTANDO`. **Solução:** uma frase dizendo que prazo, contrapartidas e equipe nunca geram `FALTANDO`.
5. **Previsão errada sobre a chave inválida:** esperava status 400 com `API_KEY_INVALID`, mas o Gemini respondeu 401/403. **Solução:** Para esse caso, não teve solução, testou mudando variáveis e funcionou, mas não teve solução pois foi uma mensagem diferente esperada apenas.

**Limitações que continuam:**

- O modelo ainda pode deduzir ou alterar dados. A proposta é um **texto base**, que precisa ser revisado.
- As respostas variam um pouco entre execuções, mesmo com temperatura 0.3.
- A mensagem de chave inválida fala em "sem permissão", o que pode confundir.
- Os erros 429 e 503 foram testados só de forma simulada na aplicação final.
- No plano gratuito, o Google pode usar os dados enviados. Por isso só foram usados dados fictícios.

---

## 6. Uso de IA no desenvolvimento

| Ferramenta | Tarefa | Resultado | Correções feitas | Como foi verificado |
|---|---|---|---|---|
| Claude Code (Claude Opus) | Explicar a API do Gemini, a criação da venv e do `.env` | Passo a passo seguido | — | Os comandos funcionaram e a chamada de teste respondeu |
| Claude Code | Gerar os scripts de experimento e os módulos da aplicação | Código separado por responsabilidade | Mudei mensagens de erro e textos da tela | Executando a aplicação e conferindo cada linha com a explicação pedida antes de rodar |
| Claude Code | Sugerir o texto da instrução de sistema | Primeira versão das regras | Reescrevi as partes da instrução com as minhas palavras. Uma sugestão de ajuste da IA foi recusada, e escrevi a minha versão | Repetindo os testes completo, sem metodologia e sem secundárias depois de cada mudança |
| Claude Code | Prever o status da chave inválida | Previu 400 com `API_KEY_INVALID` | A previsão estava errada (veio 401/403). Mantive o tratamento dos dois casos e registrei como limitação | Teste real trocando uma letra da chave |
| Claude Code | Gerar modelo de 34 testes automáticos | Testes com dublê (`Mock`) | Renomeei um teste | Rodando o pytest com e sem Wi-Fi |

Regras que defini para o uso da IA: ela só acessava a pasta do projeto, não executava nada sem a minha permissão, explicava cada mudança e nunca teve acesso à chave da API (que ficou só no `.env`). Os comandos de git e os testes foram rodados por mim, as execuções práticas, vídeos, e documentação da maioria dos procedimentos foi feita por mim.

---

## 7. Reflexão final

O desenvolvimento da atividade foi bem interessante, gostei de ter feito e já penso em algumas aplicações para o cotidiano. Uma reflexão pessoal que eu trago é que gostaria de ter usado menos o auxílio da IA e buscado mais coisas por conta própria, porém, devido ao prazo eu optei pelo uso dela em detrimento de conseguir entregar até dia 06/12/2026. O prazo dado para elaboração da atividade foi o suficiente, o problema foi pessoal, de não ter conseguido adiantar as coisas ao longo das semanas, o que acabou por deixar muita coisa acumulada para a última semana de entrega.