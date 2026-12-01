
# Análise de Chamados de Suporte Técnico

Projeto desenvolvido em Python e PostgreSQL para simular a análise de chamados de suporte técnico, utilizando dados fictícios para gerar indicadores e relatórios.

## Objetivo

Aplicar conhecimentos de Python, SQL e PostgreSQL em um cenário próximo à rotina de uma equipe de Suporte Técnico, Help Desk ou Service Desk, facilitando o acompanhamento dos chamados e a análise dos atendimentos.

## Tecnologias utilizadas

- Python
- PostgreSQL
- SQL
- Psycopg
- Python-dotenv
- Git e GitHub
- CSV

## Funcionalidades

- Leitura e processamento de arquivos CSV.
- Importação de chamados para o PostgreSQL.
- Consultas SQL para análise dos dados.
- Quantidade de chamados por categoria, prioridade e status.
- Cálculo da porcentagem de chamados resolvidos.
- Cálculo do tempo médio de resolução.
- Análise de chamados por técnico.
- Identificação de chamados pendentes e em andamento.
- Alertas para chamados pendentes de alta prioridade.
- Geração automática de relatório em TXT.

## Estrutura do projeto

```text
analise-chamados-suporte/
│
├── dados/
│   └── chamados.csv
│
├── relatorios/
│   └── relatorio_chamados.txt
│
├── .env.example
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
└── schema.sql
```

## Configuração do banco de dados

O projeto utiliza PostgreSQL para armazenar e consultar os chamados de suporte técnico.

### 1. Criar o banco de dados

No PostgreSQL, crie um banco de dados com o nome:

```sql
CREATE DATABASE analise_chamados;
```

### 2. Criar a tabela

Conecte-se ao banco de dados `analise_chamados` e execute o conteúdo do arquivo `schema.sql`.

Esse arquivo cria a tabela `chamados`, com os seguintes campos:

| Campo | Tipo |
|---|---|
| id | INTEGER |
| data_abertura | DATE |
| categoria | VARCHAR(50) |
| prioridade | VARCHAR(20) |
| status | VARCHAR(30) |
| tempo_resolucao_horas | NUMERIC(6,2) |
| tecnico | VARCHAR(100) |

### 3. Configurar as credenciais

Na pasta principal do projeto, crie um arquivo chamado `.env`.

Utilize o arquivo `.env.example` como modelo e informe suas credenciais locais do PostgreSQL:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=analise_chamados
DB_USER=postgres
DB_PASSWORD=sua_senha_aqui
```

**Importante:** o arquivo `.env` contém informações confidenciais e não deve ser publicado no GitHub. Ele já está protegido pelo `.gitignore`.

## Instalação e execução

### 1. Instalar as dependências

Com o Python instalado, execute:

```bash
pip install -r requirements.txt
```

### 2. Executar o projeto

Na pasta principal do projeto, execute:

```bash
python main.py
```

O programa fará a leitura dos dados, conexão com o PostgreSQL, importação dos chamados, execução das consultas e geração do relatório.

## Relatórios gerados

Após a execução, o projeto gera automaticamente o arquivo:

`relatorios/relatorio_chamados.txt`

O relatório apresenta indicadores e informações sobre os chamados analisados.

## Dados utilizados

Os registros utilizados neste projeto são fictícios e foram criados exclusivamente para fins de estudo e demonstração.

## Aprendizados

Durante o desenvolvimento, foram praticados:

- Manipulação de dados com Python.
- Consultas e análise de dados utilizando SQL.
- Integração entre Python e PostgreSQL.
- Organização e estruturação de projetos.
- Utilização de variáveis de ambiente para proteção de credenciais.
- Versionamento de código com Git e GitHub.


## Evidências de execução

As imagens abaixo demonstram o funcionamento do projeto e os resultados obtidos durante sua execução.

### 1. Execução do projeto em Python

![Execução Python](evidencias/01-execucao-python.png)

### 2. Banco de dados PostgreSQL

![Banco de dados PostgreSQL](evidencias/02-banco-postgresql.png)

### 3. Consultas SQL

![Resultados das consultas SQL](evidencias/03-consultas-sql.png)

### 4. Relatório gerado automaticamente

![Relatório de chamados](evidencias/04-relatorio-gerado.png)


---

**Projeto desenvolvido para fins de aprendizado e composição de portfólio na área de Tecnologia da Informação.**

