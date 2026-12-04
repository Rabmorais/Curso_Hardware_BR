# Assistente para Propostas Técnicas de uma empresa

Assistente em Python que usa um LLM para ajudar na redação de propostas técnicas.

> **Contexto:** A ideia surgiu de uma demanda real que ocorre no meu trabalho, pensando em facilitar a vida dos coordenadores que tem que redigir propostas técnicas para conseguir pegar projetos/trabalhos. Para esse projeto, a fim de resguardar o pessoal, usei uma empresa fictícia, a **Compartilhando Árvores**, baseada na empresa onde trabalho, com algumas mudanças.

## Sobre a Compartilhando Árvores

A **Compartilhando Árvores** é uma empresa do setor ambiental, faz plantio de mudas de árvores, trabalha com geoprocessamento e atua em projetos de conservação.

---

## Definições do projeto

- **qual problema será resolvido;**
    R: Os coordenadores da empresa gastam muito tempo redigindo propostas técnicas para possíveis clientes. Muitas propostas são parecidas, mudam poucos detalhes, mas precisam ser escritas uma a uma. Isso consome tempo, abre margem para erros e pode fazer as propostas saírem num padrão diferente. A aplicação recebe as informações da proposta escritas de forma simples e gera um texto base já organizado nas seções da proposta.

- **quem possui essa necessidade;**
    R: Os coordenadores da Compartilhando Árvores, que precisam elaborar e enviar propostas técnicas aos clientes para conseguir novos trabalhos.

- **qual será a entrada;**
    R: Um texto livre, escrito de forma informal (informal aqui seria ele escrevendo as informações e dados sem se importar com a formatação, do mesmo modo que pessoas fazem com ChatBox comuns) pelo coordenador, com orientações na tela sobre o que incluir.
    - **Informações essenciais** (sem elas a proposta não é gerada): objetivo, metodologia e produtos.
    - **Informações secundárias** (se faltarem, a proposta é gerada, com a marcação `[preencher]`): prazo, contrapartidas e equipe.
    - Se faltar alguma informação essencial, a aplicação avisa o que está faltando e orienta o coordenador a complementar.
    - As informações da empresa contratada (nesse caso, a Compartilhando Árvores) não precisam ser digitadas, porque a aplicação é feita para uma empresa específica.
    - **Quem confere as informações essenciais:** os dois, em duas camadas. O código barra, antes de chamar a API, um texto vazio ou curto demais (menos de 20 caracteres), sem gastar uma chamada. O LLM confere o conteúdo: se faltar objetivo, metodologia ou produtos, responde com uma linha começando com `FALTANDO:`, que o código reconhece e apresenta como "proposta não gerada". Foi escolhido assim porque só o código não conseguiria entender texto livre (a pessoa pode descrever a metodologia sem usar a palavra "metodologia"), e só o LLM gastaria uma chamada mesmo com o texto vazio.

- **qual será a saída;**
    R: Um texto de proposta técnica dividido em seções: informações da empresa, objetivo, metodologia, produtos a serem entregues, prazo, contrapartidas e equipe. As informações secundárias que não foram fornecidas aparecem marcadas como `[preencher]`, para o coordenador completar.

- **por que um LLM é adequado;**
    R: A pessoa que for usar, nesse caso pensando num coordenador, pode escrever as informações de forma simples e informal, sem se preocupar muito em como está colocando as informações. Com isso, o LLM organiza, padroniza e mantém o mesmo padrão em todas as propostas. Isso foi pensado pois, um modelo de documento (como um modelo de Word) padrão não resolve isso, porque o texto precisa se adequar a cada caso. Por exemplo, a metodologia de um plantio de grama é diferente da metodologia de um plantio de mudas de árvores. O LLM mantém o padrão textual definido e ao mesmo tempo adapta o conteúdo a cada proposta.

- **como será utilizada a interface de acesso ao LLM escolhido;**
    R: A aplicação usa a **API REST do Gemini** (Google AI Studio, plano gratuito), chamada diretamente pela biblioteca `requests`.
    - **Endereço:** `POST https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent`
    - **Autenticação:** a chave vai no cabeçalho `x-goog-api-key`. A chave fica no arquivo `.env`.
    - **O que vai no pedido (JSON):** `system_instruction` (a instrução de sistema, com o padrão da empresa), `contents` (o texto do coordenador, com o papel `user`) e `generationConfig` (temperatura, limite de tokens e nível de raciocínio).
    - **O que é extraído da resposta:** o texto em `candidates[0].content.parts[0].text` e o motivo de término em `candidates[0].finishReason` (`STOP` = terminou normalmente; `MAX_TOKENS` = foi cortado pelo limite).

- **quais parâmetros disponibilizados serão configurados;**
    R:
    - **Modelo:** `gemini-3.1-flash-lite`, configurado na variável `LLM_MODEL` do `.env`. Foi escolhido depois de três tentativas: o `gemini-2.5-flash` respondeu erro 404 (não disponível para novos usuários); o `gemini-3.8-flash` deu timeout e depois erro 503 (alta demanda); o `gemini-3.1-flash-lite` respondeu em cerca de 1 segundo no plano gratuito.
    - **Temperatura:** 0.3 (média para baixa). Alta o suficiente para elaborar os textos sem ficar travado, mas baixa o suficiente para manter o padrão entre as propostas. Nos testes, com 0.2 as respostas saíram parecidas entre si; com 1.5 o modelo variou muito e acrescentou informações que não foram pedidas, o que numa proposta técnica é um risco, porque ele pode inventar dados.
    - **Limite de tokens de saída:** 4096. Nos testes, o modelo usou 143 tokens pensando para escrever uma resposta de só 22 tokens. Uma proposta completa ocupa algumas centenas de tokens, então 4096 foi estabelecido como uma quantidade boa. Num teste com o limite em 300, a proposta foi cortada no meio da seção 4 e a aplicação avisou que a resposta podia estar incompleta.
    - **Nível de raciocínio (`thinkingLevel`):** `low`. Para reorganizar um texto em seções, o modelo não precisa de raciocínio longo; com `low` a resposta vem mais rápido e gasta menos tokens.
    - **Instrução de sistema:** o modelo atuará como assistente de elaboração de propostas técnicas da empresa Compartilhando Árvores. O texto completo está em `src/prompt.py`: dados da empresa, as 7 seções, a verificação das informações essenciais (primeiro passo) e as regras (não inventar dados, não corrigir nomes, não escrever introdução, usar `[preencher]`).
    - **Timeout:** 30 segundos. Nos testes, respostas curtas chegaram entre 1 e 2 segundos. Uma proposta completa é mais longa e pode demorar mais, então 30 segundos é um tempo legal.

- **como o código será organizado;**
    R: Cada responsabilidade fica em um arquivo separado. Só o `cliente_llm.py` acessa a internet, o que permite testar as outras partes sem chamar a API.

    | Arquivo | Responsabilidade |
    |---|---|
    | `main.py` | Interface com o usuário: mostra as orientações, captura a entrada, chama as outras partes e apresenta o resultado ou a mensagem de erro |
    | `src/config.py` | Carregamento da configuração: lê a chave e o modelo do `.env` e define temperatura, limite de tokens e timeout |
    | `src/prompt.py` | Preparação da solicitação: guarda a instrução de sistema e monta o corpo do pedido |
    | `src/cliente_llm.py` | Chamada ao modelo: envia o pedido HTTP e trata os erros de rede e de status |
    | `src/processamento.py` | Validação da entrada e tratamento da resposta: extrai o texto, detecta resposta vazia, cortada ou com `FALTANDO:` |
    | `src/erros.py` | Tipos de erro próprios da aplicação (`ErroConfiguracao`, `ErroEntrada`, `ErroLLM`, `ErroResposta`) |
    | `experimentos/` | Scripts de teste exploratório usados antes de montar a aplicação, e as anotações (`NOTAS.md`). Não fazem parte da aplicação |

    Os módulos dentro de `src/` **levantam** os erros; só o `main.py` os **captura** e mostra a mensagem ao usuário. Assim o programa nunca termina mostrando o erro técnico do Python (traceback).

- **quais erros receberão tratamento específico;**
    R:

    | Situação | Onde é detectada | Mensagem para o usuário |
    |---|---|---|
    | Chave ausente no `.env` (ou com o valor de exemplo) | `config.py` | "Erro de configuração: A chave de acesso ao Gemini (LLM_API_KEY) não foi configurada. Copie o arquivo .env.example para .env e coloque a sua chave nele." |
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

    Nenhuma mensagem mostra a chave: só o nome da variável (`LLM_API_KEY`).

- **quais casos serão utilizados nos testes.**
    R: Os testes se dividem em **reais** (executados de verdade, com a chamada ao Gemini ou provocando o problema) e **simulados** (sem chamar a API, com uma resposta falsa no lugar do Gemini).

    **Testes reais (feitos manualmente no nível Intermediário):**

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
    | Resposta cortada | Limite de tokens alterado para 300 em `config.py` | Texto cortado e aviso de resposta incompleta |

    **Testes simulados (a fazer no nível Avançado, com pytest):** limite de uso (429), serviço indisponível (503), resposta em formato inesperado e resposta vazia são difíceis de provocar de propósito, então serão testados substituindo a chamada ao Gemini por uma resposta falsa.

---

## Como executar

**Requisitos:** Python 3.12 e uma chave de API do Gemini (gratuita, gerada em [aistudio.google.com](https://aistudio.google.com) → "Get API key").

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
   No Windows, a ativação é `.venv\Scripts\activate`.
3. Instalar as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Criar o arquivo `.env` a partir do modelo:
   ```bash
   cp .env.example .env
   ```
   No Windows: `copy .env.example .env`. Depois, abrir o `.env` num editor de texto e trocar `sua_chave_de_api_aqui` pela sua chave. O `.env` fica assim:
   ```
   LLM_API_KEY=sua_chave_aqui
   LLM_MODEL=gemini-3.1-flash-lite
   ```
   O `.env` está no `.gitignore`, então a chave nunca vai para o GitHub.
5. Rodar a aplicação:
   ```bash
   python main.py
   ```
6. Digitar as informações da proposta. Para enviar, deixar uma linha em branco e apertar Enter.

---

## Exemplos de entrada e saída

Todos os dados abaixo são inventados.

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

**Saída (trecho final):** a proposta é gerada normalmente, com as seções faltantes marcadas:
```
6. Contrapartidas
[preencher]

7. Equipe
[preencher]
```

### Exemplo 3 — Sem metodologia (informação essencial)

**Entrada:**
```
Essa proposta é para o plantio de árvores na cidade de São Paulo, no bairro de Pinheiros, serão plantadas 300 árvores em regiões a serem definidas. Entregamos um relatório de acompanhamentos dos plantios mensalmente, com locais plantados e o acopmpanhamento da muda. Será feito tudo em 1 ano.
```

**Saída:** a proposta **não** é gerada.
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
- **Erros 429 e 503 testados só de forma simulada.** Eles estão tratados no código, mas não há como provocá-los de propósito; o 503 só foi visto de verdade nos experimentos, com o `gemini-3.8-flash`.
- **Plano gratuito do Gemini.** No plano gratuito o Google pode usar os dados enviados para melhorar os modelos. Por isso só foram usados dados fictícios; o uso com propostas reais exigiria o plano pago ou outra solução.

---

## Melhorias futuras (Foram pensado alguns problemas, mas por ser mais simples, optei por eliminar, mas podem vir a entrar como melhoria futura, ai coloquei aqui porque achei interessante)

- **Orçamento:** gerar um orçamento a partir dos valores informados pelo coordenador. 


