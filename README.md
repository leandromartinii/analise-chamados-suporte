# Análise de Chamados de Suporte Técnico

Projeto desenvolvido em Python e PostgreSQL para registrar, organizar e analisar chamados de suporte técnico, simulando atividades comuns de uma operação de Help Desk e Service Desk.

## Objetivo

Desenvolver uma aplicação que permita analisar chamados técnicos, acompanhar indicadores de atendimento e identificar situações que exigem atenção da equipe de suporte.

## Tecnologias utilizadas

- Python
- PostgreSQL
- SQL
- psycopg
- python-dotenv
- CSV

## Funcionalidades

- Leitura de dados de chamados por meio de arquivo CSV.
- Importação dos registros para o PostgreSQL.
- Análise de chamados por categoria e status.
- Cálculo da porcentagem de chamados resolvidos.
- Análise do tempo médio de resolução.
- Indicadores de desempenho dos técnicos.
- Identificação de chamados não resolvidos.
- Alertas para chamados de alta prioridade.
- Geração automática de relatório em TXT.

## Estrutura do projeto

```text
analise-chamados-suporte/
├── dados/
│   └── chamados.csv
├── relatorios/
│   └── relatorio_chamados.txt
├── .env
├── .gitignore
├── main.py
└── requirements.txt
```

## Como executar

### 1. Clonar o repositório

```bash
git clone [https://github.com/leandromartinii/analise-chamados-suporte]
```

### 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 3. Configurar as variáveis de ambiente

Crie um arquivo `.env` na pasta principal, utilizando como referência o arquivo `.env.example`.

Configure os dados de conexão com o PostgreSQL:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=analise_chamados
DB_USER=postgres
DB_PASSWORD=sua_senha
```

### 4. Criar o banco de dados

No PostgreSQL, crie um banco chamado `analise_chamados` e a tabela `chamados`, conforme a estrutura utilizada no projeto.

### 5. Executar a aplicação

```bash
python main.py
```

O relatório será gerado automaticamente na pasta `relatorios`.

## Resultados da análise

O conjunto de dados simulado contém 12 chamados e permite observar indicadores como:

- 75% dos chamados foram resolvidos.
- 16,67% permanecem pendentes.
- 8,33% estão em andamento.
- Hardware, Software e Rede possuem quatro chamados cada.

## Observação

Os registros utilizados neste projeto são fictícios e foram criados exclusivamente para fins de estudo e demonstração.

---

**Projeto desenvolvido para fins de aprendizado e construção de portfólio na área de Tecnologia da Informação.**
