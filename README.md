# Serviço ETL com FastAPI e PostgreSQL

Este projeto implementa um serviço em Python utilizando FastAPI para receber arquivos TXT via POST, processar os dados com Pandas (ETL), persistir em PostgreSQL e realizar higienização dos dados. O requisito especifica que não deve ser armazenado arquivo de dados. A solução foi receber o arquivo via requisição, evitanto assim a exposição dos dados.

## Requisitos

- Docker
- Docker Compose

## Como executar

1. Clone ou baixe o projeto.

2. Navegue até a pasta do projeto.

3. Execute o comando para subir os serviços:
   ```
   docker-compose up --build
   ```

4. O serviço estará disponível em http://localhost:8000

5. Use o Postman para enviar um POST para http://localhost:8000/upload com o arquivo TXT no body (form-data, key: arquivo). Ou pode acessar a url http://localhost:8000/docs clicar [POST]/ upload > Try it out, Selecionar o arquivo no computador no campo arquivo e clicar em Execute.

## Estrutura do Arquivo

O arquivo TXT tem separador por tabulação e as seguintes colunas:
- emitente
- documento
- contrato
- categoria
- qtdNota
- fatura
- valor
- data_compra
- data_pagamento

## Funcionalidades

- Recebimento de arquivo via POST
- Processamento ETL com Pandas (performático, usa chunksize)
- Persistência em PostgreSQL
- Normalização de datas (d-m-Y e d/m/Y para Y-m-d)
- Tratamento de valores para double
- Higienização: remoção de acentos, caixa alta, tratamento de erros

## Banco de Dados

- PostgreSQL rodando em container
- Tabela: dados
- Conexão via SQLAlchemy
