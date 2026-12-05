# Assistente para Propostas Técnicas de uma empresa

Assistente em Python que usa um LLM para ajudar na redação de propostas técnicas.

**Vídeo de demonstração:** *link*

> **Contexto:** A ideia surgiu de uma demanda real que ocorre no meu trabalho, pensando em facilitar a vida dos coordenadores que tem que redigir propostas técnicas para conseguir pegar projetos/trabalhos. Para esse projeto, a fim de resguardar o pessoal, usei uma empresa fictícia, a **Compartilhando Árvores**, baseada em uma empresa real, mas em um contexto fictício.

## Sobre a Compartilhando Árvores

A **Compartilhando Árvores** é uma empresa do setor ambiental, faz plantio de mudas de árvores, trabalha com geoprocessamento e atua em projetos de conservação ambiental.

---

## Definições do projeto

- **qual problema será resolvido;**
    R: Os coordenadores da empresa gastam muito tempo redigindo propostas técnicas para possíveis clientes. Muitas propostas são parecidas, mudam poucos detalhes, mas precisam ser escritas uma a uma. Isso consome tempo, abre margem para erros e pode fazer as propostas saírem num padrão diferente. A aplicação recebe as informações da proposta escritas de forma simples e gera um texto base já organizado nas seções da proposta.

- **quem possui essa necessidade;**
    R: Os coordenadores da Compartilhando Árvores, que precisam elaborar e enviar propostas técnicas aos clientes para conseguir novos trabalhos.

- **qual será a entrada;**
    R: Um texto livre, escrito de forma informal (informal aqui seria ele escrevendo as informações e dados sem se importar com a formatação, do mesmo modo que pessoas fazem com ChatBox comuns) pelo coordenador, com orientações na tela sobre o que incluir.
    - **Informações essenciais** objetivo, metodologia e produtos, caso alguma delas esteja faltando, a proposta não é gerada.
    - **Informações secundárias** prazo, contrapartidas e equipe, caso alguma delas não for informada, a proposta é gerara com uma marcação de `[preencher]`.
    - Se faltar alguma informação essencial, a aplicação avisa o que está faltando e orienta o coordenador a complementar.
    - As informações da empresa contratada (nesse caso, a Compartilhando Árvores) não precisam ser digitadas, porque a aplicação é feita para uma empresa específica.
    - **Quem confere as informações essenciais:** os dois, o código barra, antes de chamar a API, um texto vazio ou curto demais, sem gastar uma chamada. O LLM confere o conteúdo, se faltar objetivo, metodologia ou produtos, responde com uma linha começando com `FALTANDO:`, que o código reconhece e apresenta como "proposta não gerada". Foi escolhido assim porque só o código não conseguiria entender texto livre (a pessoa pode descrever a metodologia sem usar a palavra "metodologia"), e só o LLM gastaria uma chamada mesmo com o texto vazio.

- **qual será a saída;**
    R: Um texto de proposta técnica dividido em seções, sendo elas: informações da empresa, objetivo, metodologia, produtos a serem entregues, prazo, contrapartidas e equipe.

- **por que um LLM é adequado;**
    R: A pessoa que for usar, nesse caso pensando num coordenador, pode escrever as informações de forma simples e informal, sem se preocupar muito em como está colocando as informações. Com isso, o LLM organiza, padroniza e mantém o mesmo padrão em todas as propostas. Isso foi pensado pois, um modelo de documento (como um modelo de Word) padrão não resolve isso, porque o texto precisa se adequar a cada caso. Por exemplo, a metodologia de um plantio de grama é diferente da metodologia de um plantio de mudas de árvores. O LLM mantém o padrão textual definido e ao mesmo tempo adapta o conteúdo a cada proposta.

- **como será utilizada a interface de acesso;**
    R: A aplicação usa a **API REST do Gemini** (Google AI Studio, plano gratuito), chamada diretamente pela biblioteca `requests`.
    - **Endereço:** `POST https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent`
    - **Autenticação:** a chave vai no cabeçalho `x-goog-api-key`. A chave fica no arquivo `.env`.
    - **O que vai no pedido (JSON):** `system_instruction` (a instrução de sistema, com o padrão da empresa), `contents` (o texto do coordenador, com o papel `user`) e `generationConfig` (temperatura, limite de tokens e nível de raciocínio).
    - **O que é extraído da resposta:** o texto em `candidates[0].content.parts[0].text` e o motivo de término em `candidates[0].finishReason` (`STOP` = terminou normalmente; `MAX_TOKENS` = foi cortado pelo limite).

- **quais parâmetros disponibilizados serão configurados;**
    R:
    - **Modelo:** `gemini-3.1-flash-lite`, configurado na variável `LLM_MODEL` do `.env`. Acabei optando por esse modelo, pois testei 2 outros do Gemini antes, o `gemini-2.5-flash` que acabou por responder um erro 404 (não disponível para novos usuários) e o `gemini-3.8-flash` que deu timeout e depois erro 503 (alta demanda).
    - **Temperatura:** 0.3 (média para baixa). Alta o suficiente para elaborar os textos sem ficar travado, mas baixa o suficiente para manter o padrão entre as propostas. Nos testes, com 0.2 as respostas saíram parecidas entre si; com 1.5 o modelo variou muito e acrescentou informações que não foram pedidas.
    - **Limite de tokens de saída:** 4096. Nos testes, o modelo usou 143 tokens pensando para escrever uma resposta de só 22 tokens. Uma proposta completa ocupa algumas centenas de tokens, então 4096 foi estabelecido, esse valor veio de pesquisas em foruns do Reddit, onde discussões entre pessoas apresentavam esse valor. Num teste com o limite em 300, a proposta foi cortada no meio da seção 4 e a aplicação avisou que a resposta podia estar incompleta.
    - **Nível de raciocínio (`thinkingLevel`):** `low`. Para reorganizar um texto em seções, o modelo não precisa de raciocínio longo; com `low` a resposta vem mais rápido e gasta menos tokens.
    - **Instrução de sistema:** o modelo atuará como assistente de elaboração de propostas técnicas da empresa Compartilhando Árvores. O texto completo está em `src/prompt.py`: dados da empresa, as 7 seções, a verificação das informações essenciais (primeiro passo) e as regras (não inventar dados, não corrigir nomes, não escrever introdução, usar `[preencher]`).
    - **Timeout:** 30 segundos. Nos testes, respostas curtas chegaram entre 1 e 2 segundos. Uma proposta completa é mais longa e pode demorar mais, então 30 segundos é um tempo legal.
    - **Onde alterar:** modelo, temperatura, limite de tokens e timeout ficam no arquivo `.env` e podem ser mudados sem mexer no código. Se uma variável não existir, o programa usa o valor padrão; se tiver um valor inválido, mostra um erro de configuração.

    | Variável no `.env` | Padrão | Valores aceitos |
    |---|---|---|
    | `LLM_API_KEY` | `chave-api` | A chave da API do modelo, essa chave é pessoal, então a minha não está colocada, quem for testar, deve se cadastrar e obter |
    | `LLM_MODEL` | `gemini-3.1-flash-lite` | Nome de um modelo do Gemini que gera texto |
    | `LLM_TEMPERATURE` | `0.3` | Número de 0 a 2 |
    | `LLM_MAX_TOKENS` | `4096` | Número inteiro de 1 a 65536 |
    | `LLM_TIMEOUT` | `30` | Segundos, de 0.01 a 300 |

- **como o código será organizado;**
    R: As responsabilidades das funções ficam em arquivos separados. Só o `cliente_llm.py` acessa a internet, o que permite testar as outras partes sem chamar a API.

    | Arquivo | Responsabilidade |
    |---|---|
    | `main.py` | Interface com o usuário: mostra as orientações, captura a entrada, chama as outras partes e apresenta o resultado ou a mensagem de erro |
    | `src/config.py` | Carregamento da configuração: lê do `.env` a chave, o modelo, a temperatura, o limite de tokens e o timeout, e valida os valores |
    | `src/prompt.py` | Preparação da solicitação: guarda a instrução de sistema e monta o corpo do pedido |
    | `src/cliente_llm.py` | Chamada ao modelo: envia o pedido HTTP e trata os erros de rede e de status |
    | `src/processamento.py` | Validação da entrada e tratamento da resposta: extrai o texto, detecta resposta vazia, cortada ou com `FALTANDO:` |
    | `src/erros.py` | Tipos de erro próprios da aplicação (`ErroConfiguracao`, `ErroEntrada`, `ErroLLM`, `ErroResposta`) |
    | `src/registro.py` | Configuração dos registros de execução (logs) no arquivo `app.log` |
    | `tests/` | Testes automáticos (pytest), que rodam sem chamar a API |
    | `experimentos/` | Scripts de teste exploratório usados antes de montar a aplicação, e as anotações (`NOTAS.md`). Não fazem parte da aplicação oficial |

    Os módulos dentro de `src/` levantam os erros; só o `main.py` os captura e mostra a mensagem ao usuário.

- **quais erros receberão tratamento específico;**
    R:

    | Situação | Onde é detectada | Mensagem para o usuário |
    |---|---|---|
    | Chave ausente no `.env`  | `config.py` | "Erro de configuração: A chave de acesso ao Gemini (LLM_API_KEY) não foi configurada. Copie o arquivo .env.example para .env e coloque a sua chave nele." |
    | Parâmetro inválido no `.env` | `config.py` | "Erro de configuração: O valor de LLM_TEMPERATURE no .env ('abc') não é um número válido." ou "... deve estar entre 0.01 e 300." |
    | Entrada vazia | `processamento.py` | "Atenção: O texto está vazio. Descreva a proposta antes de enviar." (e pede o texto de novo) |
    | Entrada curta demais (menos de 20 caracteres) | `processamento.py` | "Atenção: O texto está curto demais. Descreva pelo menos o objetivo, a metodologia e os produtos." (e pede de novo) |
    | Chave inválida (status 401 ou 403) | `cliente_llm.py` | "Erro: A chave de acesso não tem permissão para usar este serviço." |
    | Chave inválida (status 400 com `API_KEY_INVALID`) | `cliente_llm.py` | "Erro: A chave de acesso é inválida. Confira a LLM_API_KEY no arquivo denominado de .env." |
    | Modelo inexistente (status 404) | `cliente_llm.py` | "Erro: O modelo '...' não foi encontrado. Confira a LLM_MODEL no arquivo denominado de .env." |
    | Limite de uso atingido (status 429) | `cliente_llm.py` | "Erro: Limite de uso do serviço atingido. Tente novamente mais tarde." |
    | Serviço indisponível (status 500 a 599, ex.: 503) | `cliente_llm.py` | "Erro: O serviço de IA está indisponível no momento. Tente novamente mais tarde." |
    | Sem internet | `cliente_llm.py` | "Erro: Ocorreu um erro ao tentar se conectar ao serviço. Verifique sua conexão com a internet." |
    | Demora acima do timeout | `cliente_llm.py` | "Erro: O serviço demorou mais de 30 segundos para responder. Por favor, tente novamente." |
    | Outra falha de comunicação | `cliente_llm.py` | "Erro: Falha de comunicação com o serviço. Tente novamente." |
    | Outro status não previsto | `cliente_llm.py` | "Erro: O serviço recusou o pedido (código ...)." |
    | Resposta que não é JSON ou sem o campo do texto | `cliente_llm.py` / `processamento.py` | "Erro: O serviço respondeu em um formato inesperado..." |
    | Resposta vazia | `processamento.py` | "Erro: O serviço devolveu uma resposta vazia. Tente novamente." |
    | Resposta cortada pelo limite de tokens | `processamento.py` | Mostra o texto e avisa: "Atenção: a resposta atingiu o limite de tamanho e pode estar incompleta." |
    | Falta informação essencial | LLM + `processamento.py` | "A proposta não foi gerada porque faltam informações essenciais." seguido da linha `FALTANDO: ...` |

- **quais casos forão utilizados nos testes.**
    R: Foram feitos testes reis, aqueles que foram executados de verdade, com a chamada ao Gemini, provocando o problema ou por acaso. E o testes simulados, que foram feitos via pytest, sem chamar a API, com uma resposta falsa no lugar do Gemini.

    **Testes reais (feitos manualmente, executando a aplicação):**

    | Teste | Como foi provocado | Resultado |
    |---|---|---|
    | Proposta completa | Texto com todas as informações | Proposta gerada nas 7 seções |
    | Sem equipe e contrapartidas | Texto sem essas duas informações | Proposta gerada com `[preencher]` |
    | Sem metodologia | Texto sem a descrição de como será feito | Proposta não gerada, `FALTANDO: Metodologia` |
    | Entrada vazia | Enter sem digitar nada | Aviso e novo pedido do texto |
    | Entrada curta | Digitar só "plantio" | Aviso e novo pedido do texto |
    | Credencial ausente | Linha da chave comentada no `.env` | Mensagem de configuração, sem chamar a API |
    | Credencial inválida | Uma letra da chave trocada no `.env` | Mensagem de chave sem permissão (o Gemini respondeu 401/403) |
    | Modelo inexistente | `LLM_MODEL` com um nome inventado | Mensagem de modelo não encontrado |
    | Sem internet | Wi-Fi desligado | Mensagem de falha de conexão |
    | Timeout | Timeout alterado para 0.01 s em `config.py` | Mensagem de demora |
    | Resposta cortada | Limite de tokens alterado para 300 | Texto cortado e aviso de resposta incompleta |
    | Resposta vazia | `LLM_MAX_TOKENS=2` no `.env` (o modelo gasta os tokens "pensando" e não sobra nada para o texto) | Mensagem de resposta vazia |
    | Parâmetro inválido | `LLM_TEMPERATURE=abc`, `LLM_MAX_TOKENS` e `LLM_TIMEOUT` fora da faixa no `.env` | Mensagem de configuração, sem chamar a API |
    | Registros sem dados sensíveis | Execuções normais e com erro, depois `grep -c` no `app.log` procurando a chave e um nome do texto | 0 ocorrências nos dois casos |

    **Testes simulados (com pytest):** 34 testes que rodam sem internet e sem chamar o Gemini. A chamada HTTP é substituída por um dublê (`Mock`) que devolve a resposta que o teste quiser. Isso cobre os casos difíceis de provocar de propósito, como limite de uso (429), serviço indisponível (503) e resposta em formato inesperado. 

---

## Como executar

**Requisitos:**
- Python 3.12 (desenvolvido e testado com Python 3.12.3, no Linux Mint 26 (versões baseada em ubuntu podem conseguir executar sem grandes alteralções))
- Uma chave de API do Gemini (gratuita, gerada em [aistudio.google.com](https://aistudio.google.com))

**Bibliotecas** (instaladas pelo `requirements.txt`, com as versões fixadas):

| Biblioteca | Versão | Para que serve |
|---|---|---|
| `requests` | 2.34.2 | Fazer a chamada HTTP à API do Gemini |
| `python-dotenv` | 1.2.4 | Ler as configurações do arquivo `.env` |
| `pytest` | 9.2.0 | Rodar os testes automáticos |

1. Clonar o repositório e entrar na pasta:
   ```bash
   git clone https://github.com/Rabmorais/Curso_Hardware_BR.git
   cd Curso_Hardware_BR
   ```
2. Criar e ativar o ambiente virtual:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   Como trabalhei no linux, alguns comandos são direferentes do que do Windows. Para clocar com `git` e entrar na pasta com `cd` é igual, para ativar o ambiente, o Windows, a ativação é `.venv\Scripts\activate`.

3. Instalar as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Criar o arquivo `.env` a partir do modelo:
   ```bash
   cp .env.example .env
   ```
   No Windows: `copy .env.example .env`. O `.env` e o `.env.example` são arquivos ocultos (o nome começa com ponto), por isso não aparecem no `ls` comum. Para vê-los, use `ls -a`. No gerenciador de arquivos do Linux, aperte **Ctrl+H** para mostrar os ocultos. Depois, abrir o `.env` num editor de texto e trocar `sua_chave_de_api_aqui` pela sua chave. O `.env` fica assim:
   ```
   LLM_API_KEY=sua_chave_aqui
   LLM_MODEL=gemini-3.1-flash-lite
   LLM_TEMPERATURE=0.3
   LLM_MAX_TOKENS=4096
   LLM_TIMEOUT=30
   ```
5. Rodar a aplicação (sempre a partir da raiz do projeto):
   ```bash
   python main.py
   ```
6. Digitar as informações da proposta. Para enviar, deixar uma linha em branco e apertar Enter.
7. Para rodar os testes automáticos, que não precisam de chave nem de internet:
   ```bash
   python -m pytest -v
   ```

---

## Registros (logs)

Cada execução acrescenta linhas no arquivo `app.log`, na raiz do projeto, para ajudar a entender o que aconteceu.

| É registrado | Nunca é registrado |
|---|---|
| Data e hora de cada evento | A chave de acesso |
| Modelo, temperatura, limite de tokens e timeout usados | O texto digitado pelo coordenador |
| Tamanho da entrada (número de caracteres) | O texto da proposta gerada |
| Status HTTP e tempo de resposta | Nomes, locais ou outros dados do cliente |
| Motivo de término e tokens usados | |
| Resultado (proposta gerada, cortada ou não gerada) e tipo de erro | |

Exemplo de uma execução testada:
```
2026-12-04 21:20:21 INFO Início da execução
2026-12-04 21:20:21 INFO Configuração carregada | modelo=gemini-3.1-flash-lite | temperatura=0.3 | max_tokens=4096 | timeout=30.0
2026-12-04 21:20:34 INFO Entrada recebida | caracteres=826
2026-12-04 21:20:34 INFO Chamada ao LLM enviada | modelo=gemini-3.1-flash-lite
2026-12-04 21:20:36 INFO Resposta do LLM | status=200 | tempo=2.07s
2026-12-04 21:20:36 INFO Resposta processada | motivo=STOP | caracteres=1204 | tokens_resposta=318 | tokens_raciocinio=107
2026-12-04 21:20:36 INFO Resultado | proposta gerada
```

---

## Testes automáticos

Os testes ficam na pasta `tests/` e usam o pytest. É importante salientar que nenhum deles chama o Gemini. Onde seria feita a chamada HTTP, entra um dublê (`unittest.mock.Mock`) que devolve uma resposta inventada. Por isso rodam sem internet, sem chave e sem gastar a cota da API (foi conferido rodando com o Wi-Fi desligado).

| Arquivo | O que testa |
|---|---|
| `tests/test_processamento.py` | Entrada vazia, só com espaços, curta e válida; extração do texto; detecção de resposta cortada; resposta sem o campo esperado, com lista vazia e com texto vazio; reconhecimento do `FALTANDO:` |
| `tests/test_prompt.py` | O pedido inclui a instrução de sistema, o texto do coordenador e os parâmetros; a instrução contém as regras principais |
| `tests/test_config.py` | Chave ausente e com valor de exemplo; valores padrão; leitura dos parâmetros; temperatura que não é número; timeout fora da faixa |
| `tests/test_cliente_llm.py` | Chamada com sucesso; a chave vai no cabeçalho e não na URL; status 401, 403, 404, 429, 500, 503 e desconhecido; 400 com `API_KEY_INVALID`; timeout; sem internet; resposta que não é JSON |

Resultado: **34 testes, todos passando** (Python 3.12.3, pytest 9.2.0).

---

## Exemplos de entrada e saída

Todos os dados inseridos como pedido para elaboração da proposta são invetados, porém, as respostas trazidas pelo modelo são o que realmente o modelo trouxe nos testes.

### Exemplo 1 — Proposta completa

**Entrada:**
```
Essa proposta é para o plantio de árvores na cidade de São Paulo, no bairro de Pinheiros, serão plantadas 300 árvores em regiões a serem definidas. Serão plantadas apenas espécies nativas de pequeno porte a fim de não impactar na rede. As árvores plantadas em praças serão plantadas em espaços verdes, em calçadas, será aberto o buraco, delimirado a faixa verde e plantada ali. Entregamos um relatório de acompanhamentos dos plantios mensalmente, com locais plantados e o acopmpanhamento da muda. Será feito tudo em 1 ano.
A equipe será composta por João Barreto, engenheiro florestal, Marcia Silva, coordenadora de plantio, e Pedro Albuquerque, Jairo Gome e Janaina Freire, técnicos de campo de plantio.
Como contrapartida, a contratante deve informar os locais onde será feito o plantio e aprovar as espécies de mudas nativas.
```

**Saída:**
```
1. Informações da empresa
A Compartilhando Árvores atua no setor ambiental, especializada em plantio de mudas de árvores, geoprocessamento (elaboração de mapas e análises geoespaciais) e projetos de conservação.

2. Objetivo
Realizar o plantio de 300 árvores de espécies nativas de pequeno porte na cidade de São Paulo, no bairro de Pinheiros, em regiões a serem definidas, visando a não interferência na rede elétrica.

3. Metodologia
O plantio será executado conforme as características do local:
- Em praças: as mudas serão plantadas em espaços verdes existentes.
- Em calçadas: será realizada a abertura de buraco, delimitada a faixa verde e efetuado o plantio da muda.

4. Produtos a serem entregues
Relatório de acompanhamento mensal dos plantios, contendo a indicação dos locais plantados e o acompanhamento do desenvolvimento das mudas.

5. Prazo
1 ano.

6. Contrapartidas
A contratante deve informar os locais onde será realizado o plantio e aprovar as espécies de mudas nativas a serem utilizadas.

7. Equipe
- João Barreto (Engenheiro Florestal)
- Marcia Silva (Coordenadora de plantio)
- Pedro Albuquerque (Técnico de campo de plantio)
- Jairo Gome (Técnico de campo de plantio)
- Janaina Freire (Técnica de campo de plantio)
```

### Exemplo 2 — Sem equipe e sem contrapartidas (informações secundárias)

**Entrada:** o mesmo texto do Exemplo 1, sem as duas últimas linhas (equipe e contrapartida).

**Saída (trecho final):** 
```
**1. Informações da empresa**
A Compartilhando Árvores atua no setor ambiental, especializada em projetos de plantio de mudas de árvores, geoprocessamento (elaboração de mapas e análises geoespaciais) e projetos de conservação.

**2. Objetivo**
Realizar o plantio de 300 mudas de árvores de espécies nativas de pequeno porte no bairro de Pinheiros, na cidade de São Paulo, visando a arborização urbana sem comprometer a rede elétrica ou infraestrutura local.

**3. Metodologia**
O projeto será executado através das seguintes etapas:
*   Definição das áreas de plantio no bairro de Pinheiros.
*   Seleção exclusiva de espécies nativas de pequeno porte, adequadas para evitar interferências na rede elétrica.
*   Execução do plantio em praças, utilizando espaços verdes existentes.
*   Execução do plantio em calçadas, mediante a abertura de berços (buracos) e delimitação de faixas verdes para o acomodamento das mudas.

**4. Produtos a serem entregues**
*   Relatório mensal de acompanhamento dos plantios, contendo dados técnicos e o registro do desenvolvimento das mudas.

**5. Prazo**
1 ano.

**6. Contrapartidas**
[preencher]

**7. Equipe**
[preencher]
```

### Exemplo 3 — Sem metodologia (informação essencial)

**Entrada:**
```
Essa proposta é para o plantio de árvores na cidade de São Paulo, no bairro de Pinheiros, serão plantadas 300 árvores em regiões a serem definidas. Entregamos um relatório de acompanhamentos dos plantios mensalmente, com locais plantados e o acopmpanhamento da muda. Será feito tudo em 1 ano.
```

**Saída:** 
```
A proposta não foi gerada porque faltam informações essenciais.

FALTANDO: Metodologia. Por favor, descreva detalhadamente como o trabalho será executado (técnicas, etapas ou procedimentos, como a abertura das covas e o plantio das mudas) para que eu possa elaborar a proposta.
```

### Exemplo 4 — Entrada vazia e credencial ausente

Enter sem digitar nada (a aplicação pede o texto de novo, sem chamar a API):
```
Atenção: O texto está vazio. Descreva a proposta antes de enviar.
```

Linha da chave removida do `.env`:
```
Erro de configuração: A chave de acesso ao Gemini (LLM_API_KEY) não foi configurada. Copie o arquivo .env.example para .env e coloque a sua chave nele.
```

---

## Limitações conhecidas

- **O modelo pode alterar ou deduzir dados, mesmo com a regra de não inventar.** Nas primeiras versões, o nome "Jairo Gome" foi trocado para "Jairo Gomes" e o modelo começava com "Aqui está a proposta técnica...". Isso foi corrigido com regras novas na instrução de sistema, mas não há garantia de que nunca volte a acontecer. Ele ainda interpreta "rede" como "rede elétrica", sem o coordenador ter dito. Por isso a proposta gerada é um **texto base**, que o coordenador precisa revisar antes de enviar.
- **Ajustar a instrução de sistema tem efeitos colaterais.** Duas vezes, uma mudança feita para corrigir um problema quebrou outro caso: depois das regras contra introdução e nomes alterados, o teste sem metodologia passou a gerar a proposta inventando a metodologia; depois do reforço da verificação, a falta de equipe e contrapartidas passou a gerar `FALTANDO`. Os dois casos foram corrigidos, e a lição foi repetir todos os testes depois de cada mudança na instrução.
- **As respostas variam entre execuções.** Mesmo com temperatura 0.3, a formatação e as palavras mudam um pouco a cada vez (ex.: metodologia em lista ou em parágrafo).
- **A mensagem de chave inválida pode confundir.** Ao trocar uma letra da chave, o Gemini respondeu com status 401/403 (e não 400, como esperado), e a mensagem exibida fala em "sem permissão", quando o problema é a chave errada.
- **Erros 429 e 503 testados só de forma simulada.** Eles estão tratados no código e cobertos pelos testes automáticos, mas não há como provocá-los de propósito; o 503 só foi visto de verdade nos experimentos, com o `gemini-3.8-flash`.
- **Plano gratuito do Gemini.** No plano gratuito o Google pode usar os dados enviados para melhorar os modelos. Por isso só foram usados dados fictícios; o uso com propostas reais exigiria o plano pago ou outra solução.

---

## Melhorias futuras (Foram pensado alguns problemas, mas por ser mais simples, optei por eliminar, mas podem vir a entrar como melhoria futura, ai coloquei aqui porque achei interessante)

- **Orçamento:** gerar um orçamento a partir dos valores informados pelo coordenador. 

