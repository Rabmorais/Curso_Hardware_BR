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
    - *(ver ainda!!!)*

- **qual será a saída;**
    R: Um texto de proposta técnica dividido em seções: informações da empresa, objetivo, metodologia, produtos a serem entregues, prazo, contrapartidas e equipe. As informações secundárias que não foram fornecidas aparecem marcadas como `[preencher]`, para o coordenador completar.

- **por que um LLM é adequado;**
    R: A pessoa que for usar, nesse caso pensando num coordenador, pode escrever as informações de forma simples e informal, sem se preocupar muito em como está colocando as informações. Com isso, o LLM organiza, padroniza e mantém o mesmo padrão em todas as propostas. Isso foi pensado pois, um modelo de documento (como um modelo de Word) padrão não resolve isso, porque o texto precisa se adequar a cada caso. Por exemplo, a metodologia de um plantio de grama é diferente da metodologia de um plantio de mudas de árvores. O LLM mantém o padrão textual definido e ao mesmo tempo adapta o conteúdo a cada proposta.

- **como será utilizada a interface de acesso ao LLM escolhido;**
    R: *(ver ainda !!!)*

- **quais parâmetros disponibilizados serão configurados;**
    R:
    - **Modelo:** *(avaliar ainda qual !!! )*
    - **Temperatura:** 0.3 (média para baixa). Alta o suficiente para elaborar os textos sem ficar travado, mas baixa o suficiente para manter o padrão entre as propostas. Nos testes, com 0.2 as respostas saíram parecidas entre si; com 1.5 o modelo variou muito e acrescentou informações que não foram pedidas (ex.: "espécies nativas"), o que numa proposta técnica é um risco, porque ele pode inventar dados.
    - **Limite de tokens de saída:** *(valor a definir !)* Nos testes, o modelo usou 143 tokens "pensando" (raciocínio interno) para escrever uma resposta de só 22 tokens. Esse raciocínio também conta dentro do limite, então o limite não pode ser baixo demais, senão a resposta pode sair cortada ou vazia.
    - **Instrução de sistema:** o modelo atuará como assistente de elaboração de propostas técnicas da empresa Compartilhando Árvores.
    - **Timeout:** 30 segundos. Nos testes, respostas curtas chegaram entre 1 e 2 segundos. Uma proposta completa é mais longa e pode demorar mais, então 30 segundos dá uma boa margem sem deixar o usuário esperando à toa.

- **como o código será organizado;**
    R: *(ver ainda)*

- **quais erros receberão tratamento específico;**
    R: *(ver ainda!)*

- **quais casos serão utilizados nos testes.**
    R: *(ver ainda)*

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
   No Windows: `copy .env.example .env`. Depois, abrir o `.env` num editor de texto e trocar `sua_chave_de_api_aqui` pela sua chave.
5. Rodar a aplicação:
   ```bash
   python main.py
   ```
6. Digitar as informações da proposta. Para enviar, deixar uma linha em branco e apertar Enter.

---

## Exemplos de entrada e saída

Todos os dados abaixo são fictícios.

### Exemplo 1 — Proposta completa

**Entrada:**
```
Essa proposta é para o plantio de árvores na cidade de São Paulo, no bairro de Pinheiros, serão plantadas 300 árvores em regiões a serem definidas. Serão plantadas apenas espécies nativas de pequeno porte a fim de não impactar na rede. As árvores plantadas em praças serão plantadas em espaços verdes, em calçadas, será aberto o buraco, delimirado a faixa verde e plantada ali. Entregamos um relatório de acompanhamentos dos plantios mensalmente, com locais plantados e o acopmpanhamento da muda. Será feito tudo em 1 ano.
A equipe será composta por João Barreto, engenheiro florestal, Marcia Silva, coordenadora de plantio, e Pedro Albuquerque, Jairo Gome e Janaina Freire, técnicos de campo de plantio.
Como contrapartida, a contratante deve informar os locais onde será feito o plantio e aprovar as espécies de mudas nativas.
```

**Saída:**
```
Aqui está a proposta técnica elaborada com base nas informações fornecidas:

---

**PROPOSTA TÉCNICA**

**1. Informações da empresa**
A **Compartilhando Árvores** atua no setor ambiental, especializada em projetos de plantio de mudas de árvores, geoprocessamento (elaboração de mapas e análises geoespaciais) e projetos de conservação.

**2. Objetivo**
Realizar o plantio de 300 árvores de espécies nativas de pequeno porte no bairro de Pinheiros, na cidade de São Paulo, em regiões a serem definidas, visando a arborização urbana sem impactos à rede elétrica.

**3. Metodologia**
O projeto será executado considerando as especificidades de cada local de plantio:
*   **Em praças:** O plantio será realizado em espaços verdes já existentes.
*   **Em calçadas:** Será realizada a abertura de berços (buracos), delimitação da faixa verde e o plantio das mudas.
*   **Seleção de espécies:** Serão utilizadas exclusivamente espécies nativas de pequeno porte, garantindo a compatibilidade com a infraestrutura urbana.

**4. Produtos a serem entregues**
*   Relatório mensal de acompanhamento dos plantios, contendo o registro dos locais plantados e o monitoramento do desenvolvimento das mudas.

**5. Prazo**
O cronograma total para a execução do projeto é de 1 ano.

**6. Contrapartidas**
Para a viabilização do projeto, cabe à contratante:
*   Indicar os locais onde será realizado o plantio;
*   Aprovar as espécies de mudas nativas selecionadas.

**7. Equipe**
*   João Barreto (Engenheiro Florestal)
*   Marcia Silva (Coordenadora de Plantio)
*   Pedro Albuquerque (Técnico de campo de plantio)
*   Jairo Gomes (Técnico de campo de plantio)
*   Janaina Freire (Técnica de campo de plantio)
```

### Exemplo 2 — Sem equipe e sem contrapartidas (informações secundárias)

**Entrada:** o mesmo texto do Exemplo 1, sem as duas últimas linhas (equipe e contrapartida).

**Saída (trecho final):** a proposta é gerada normalmente, com as seções faltantes marcadas:
```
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

**Saída:** a proposta **não** é gerada.
```
FALTANDO: Metodologia. Por favor, descreva as etapas técnicas e os procedimentos que serão utilizados para realizar o plantio e o monitoramento das árvores para que eu possa completar a proposta.
```

---

## Limitações conhecidas

- **O modelo pode alterar dados, mesmo com a regra de não inventar.** No Exemplo 1, o nome "Jairo Gome" foi escrito pelo coordenador e o modelo trocou para "Jairo Gomes", provavelmente achando que era erro de digitação. Também acrescentou detalhes pequenos não informados (ex.: interpretou "rede" como "rede elétrica"). Por isso a proposta gerada é um **texto base**, que o coordenador precisa revisar antes de enviar.
- **Texto extra fora das seções.** Às vezes o modelo começa com frases como "Aqui está a proposta técnica..." antes das seções.
- **Saída com formatação Markdown.** O texto vem com `**negrito**` e `*` de lista, que aparecem como símbolos no terminal.

---

## Melhorias futuras (Foram pensado alguns problemas, mas por ser mais simples, optei por eliminar, mas podem vir a entrar como melhoria futura, ai coloquei aqui porque achei interessante)

- **Orçamento:** gerar um orçamento a partir dos valores informados pelo coordenador. 

## Privacidade

Nos testes serão usados apenas dados fictícios. Propostas reais contêm dados de clientes, então o uso real exige atenção à LGPD e à política de dados do provedor do LLM.
