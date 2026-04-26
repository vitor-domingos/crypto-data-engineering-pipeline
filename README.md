 **Crypto Data Pipeline: End-to-End Big Data & BI**

Este projeto demonstra a construção de uma pipeline de dados completa (ETL) para monitoramento de criptomoedas, integrando Python, um Data Lake local com particionamento Hive, Google BigQuery e Looker Studio.

**Arquitetura do Projeto**

A pipeline foi desenhada seguindo as melhores práticas de Engenharia de Dados para garantir escalabilidade e organização:

**Extração:** Script Python que consome dados em tempo real da API pública do CoinGecko.

**Data Lake (Storage):** Armazenamento local simulando um Data Lake em nuvem, utilizando o formato Apache Parquet (colunar) e organização por particionamento Hive (year/month/day).

**Data Warehouse:** Ingestão automatizada para o Google BigQuery utilizando Service Accounts para autenticação segura e gerenciamento de permissões (IAM).

***Business Intelligence:** Criação de um dashboard interativo no Looker Studio para análise de preços, volumes e market cap.

![Tabela BigQuery](img/bigquery_table_preview.png)


**Tecnologias e Conceitos Utilizados**

**Linguagem:** Python 3.x

**Armazenamento de Big Data:** Apache Parquet (via PyArrow)

**Data Warehousing:** Google BigQuery (Sandbox)

**Visualização de Dados:** Looker Studio

**Segurança e Governança:** Identidades Gerenciadas (Service Accounts) e .gitignore para proteção de dados sensíveis.

**Estrutura do Projeto**

├── my_local_datalake/       # Estrutura de pastas particionadas (Data Lake)
│   └── raw/
│       └── year=2024/
│           └── month=10/
│               └── day=28/
│                   └── crypto_data.parquet
├── img/                     # Imagens do Dashboard e Arquitetura
├── main.py                  # Script principal de ETL (Extract, Transform, Load)
├── credentials.json         # Chave da Service Account (Não incluída no repositório)
└── .gitignore               # Proteção contra vazamento de credenciais

**Como o Projeto Funciona**

**Configuração na Nuvem:** O ambiente foi preparado no Google Cloud com a criação de um Dataset no BigQuery e uma conta de serviço com permissões de escrita.

**Execução da Pipeline:** Ao rodar o script main.py, o sistema busca as 50 principais criptomoedas, cria automaticamente a estrutura de pastas do dia atual no Data Lake e salva o arquivo Parquet.

**Carga Automatizada:** O arquivo gerado é enviado para o BigQuery preservando os tipos de dados e acumulando o histórico para análises temporais.

**Análise de BI:** O Looker Studio consome diretamente a tabela do BigQuery, permitindo filtros por moeda e visualização de market share.

**Diferenciais Técnicos deste Projeto**

**Uso de Formato Colunar (Parquet):** Diferente de CSVs comuns, o uso de Parquet demonstra conhecimento em otimização de performance e redução de custos de processamento em nuvem.

**Particionamento Hive:** A organização year/month/day permite que sistemas de Big Data leiam apenas os arquivos necessários, uma prática essencial em ambientes corporativos.

**Segurança de Credenciais:** O projeto foi construído para não expor chaves de API ou senhas, utilizando boas práticas de desenvolvimento.

**Resultado Final (Dashboard)**

O dashboard final permite visualizar:

**Preço atualizado das moedas extraídas.**

**Gráfico de participação de mercado (Market Cap).**

**Histórico de extrações para acompanhamento de variações.**

![Dashboard Looker Studio](img/looker_crypto_dashboard.png)

Desenvolvido por **[Vitor Domingos Martins]**

Engenheiro de Dados em formação
