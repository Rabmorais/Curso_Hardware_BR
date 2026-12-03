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
    - **Temperatura:** média para baixa. Alta o suficiente para elaborar os textos sem ficar travado, mas baixa o suficiente para manter o padrão entre as propostas. *(valor a definir !!!)*
    - **Limite de tokens de saída:** *(valor a definir !)* Nos testes, o modelo usou 143 tokens "pensando" (raciocínio interno) para escrever uma resposta de só 22 tokens. Esse raciocínio também conta dentro do limite, então o limite não pode ser baixo demais, senão a resposta pode sair cortada ou vazia.
    - **Instrução de sistema:** o modelo atuará como assistente de elaboração de propostas técnicas da empresa Compartilhando Árvores.
    - **Timeout:** *(a definir, considerando respostas curtas e longas)*

- **como o código será organizado;**
    R: *(ver ainda)*

- **quais erros receberão tratamento específico;**
    R: *(ver ainda!)*

- **quais casos serão utilizados nos testes.**
    R: *(ver ainda)*

---

## Melhorias futuras (Foram pensado alguns problemas, mas por ser mais simples, optei por eliminar, mas podem vir a entrar como melhoria futura, ai coloquei aqui porque achei interessante)

- **Orçamento:** gerar um orçamento a partir dos valores informados pelo coordenador. 

## Privacidade

Nos testes serão usados apenas dados fictícios. Propostas reais contêm dados de clientes, então o uso real exige atenção à LGPD e à política de dados do provedor do LLM.
