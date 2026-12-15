# Olist E-commerce | End-to-End Data Pipeline

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-003B57?style=for-the-badge)
![ETL](https://img.shields.io/badge/ETL-00897B?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Data Quality](https://img.shields.io/badge/Data_Quality-2E8B57?style=for-the-badge)

**Data Engineering | Data Analytics | Analytics Engineering | Business Intelligence**

Desenvolvimento de um pipeline de dados de ponta a ponta
para análise de desempenho comercial, financeiro e
logístico de um e-commerce brasileiro.

O projeto utiliza dados históricos da Olist e integra
processos de extração, transformação, armazenamento,
validação e análise de dados com Python e PostgreSQL.

---

## 1. Resumo executivo

Este projeto foi desenvolvido com o objetivo de construir
uma estrutura analítica confiável para a geração de
indicadores de negócio a partir de múltiplas fontes
de dados relacionais.

A solução contempla desde a aquisição automatizada dos
dados até a construção de uma camada analítica,
considerando integridade referencial, qualidade dos
dados e consistência dos indicadores financeiros.

O projeto também foi utilizado em contexto educacional
para demonstrar aplicações práticas de Engenharia e
Análise de Dados.

### Principais resultados

| Indicador | Resultado |
|---|---:|
| Pedidos processados | 99.441 |
| Registros de clientes | 99.441 |
| Registros de itens | 112.650 |
| Registros de pagamentos | 103.886 |
| Pedidos entregues | 96.478 |
| Percentual de pedidos entregues | 97,02% |
| Pedidos sem itens associados | 775 |
| Pedidos sem pagamentos associados | 1 |
| Pedidos distintos na camada analítica | 99.441 |

Os resultados correspondem à execução realizada sobre
a base histórica utilizada no projeto.

---

## 2. Problema de negócio

Empresas de e-commerce trabalham com diferentes
estruturas de dados relacionadas a clientes, pedidos,
produtos, pagamentos e logística.

A integração inadequada dessas informações pode gerar
duplicações, inconsistências financeiras e distorções
nos indicadores utilizados para a tomada de decisões.

O desafio deste projeto consiste em construir um
pipeline capaz de transformar dados transacionais em
informações analíticas confiáveis.

### Perguntas de negócio

- Quais estados apresentam maior volume de vendas?
- Como os valores comercializados evoluem mensalmente?
- Como o custo médio de frete varia entre os estados?
- Quais formas de pagamento apresentam maior valor médio?
- Qual é a distribuição dos status dos pedidos?
- Quais estados apresentam maior percentual de atrasos?
- Existem divergências entre os valores dos pedidos
  e os pagamentos registrados?
- Como evitar duplicações durante a integração de tabelas?

---

## 3. Arquitetura da solução

```mermaid
flowchart TD

    A["Kaggle - Olist Dataset"] --> B["Python - KaggleHub"]
    B --> C["Extração dos arquivos CSV"]
    C --> D["PostgreSQL - Raw"]
    D --> E["Transformação com Python"]
    E --> F["Data Quality"]
    F --> G["Silver - Dados tratados"]
    F --> H["Registros rejeitados"]
    G --> I["Gold - Modelo analítico"]
    I --> J["SQL - Indicadores"]
    I --> K["Python - Análise exploratória"]
    J --> L["Relatórios"]
    K --> M["Visualizações"]
    L --> N["Conclusões de negócio"]
    M --> N
```

### Camadas de dados

| Camada | Responsabilidade |
|---|---|
| Raw | Preservação dos dados originais |
| Silver | Tratamento, tipagem e integridade |
| Gold | Consolidação e indicadores analíticos |

---

## 4. Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Automação e processamento |
| PostgreSQL | Armazenamento relacional |
| SQL | Modelagem e consultas analíticas |
| Pandas | Manipulação e análise de dados |
| Matplotlib | Visualização de dados |
| Psycopg2 | Integração Python e PostgreSQL |
| KaggleHub | Aquisição dos dados |
| Google Colab | Ambiente de desenvolvimento |
| Git e GitHub | Versionamento e documentação |

---

## 5. Fonte dos dados

O projeto utiliza o conjunto público de dados
Brazilian E-Commerce Public Dataset by Olist.

[Consultar dataset no Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

### Tabelas utilizadas

| Tabela | Descrição | Registros |
|---|---|---:|
| customers | Cadastro associado aos pedidos | 99.441 |
| orders | Pedidos realizados | 99.441 |
| order_items | Itens dos pedidos | 112.650 |
| payments | Pagamentos registrados | 103.886 |

O escopo utiliza quatro arquivos da base original.

Os dados são históricos e não representam
necessariamente a operação atual da empresa.

---

## 6. Modelagem relacional

```mermaid
erDiagram

    CUSTOMERS ||--o{ ORDERS : possui
    ORDERS ||--o{ ORDER_ITEMS : contem
    ORDERS ||--o{ PAYMENTS : recebe

    CUSTOMERS {
        string customer_id PK
        string customer_unique_id
        string customer_city
        string customer_state
    }

    ORDERS {
        string order_id PK
        string customer_id FK
        string order_status
        timestamp order_purchase_timestamp
        timestamp order_delivered_customer_date
        timestamp order_estimated_delivery_date
    }

    ORDER_ITEMS {
        string order_id PK,FK
        int order_item_id PK
        string product_id
        string seller_id
        decimal price
        decimal freight_value
    }

    PAYMENTS {
        string order_id PK,FK
        int payment_sequential PK
        string payment_type
        int payment_installments
        decimal payment_value
    }
```

O diagrama apresenta uma visão simplificada das
entidades e dos principais atributos utilizados.

---

## 7. Engenharia de Dados e ETL

O pipeline foi organizado em módulos independentes
para facilitar a manutenção e a reutilização dos códigos.

### Extração

- Aquisição automatizada pelo KaggleHub.
- Leitura de arquivos CSV.
- Preservação dos dados originais.
- Carregamento na camada Raw.

### Transformação

- Padronização de tipos de dados.
- Tratamento de campos textuais.
- Conversão de datas e valores monetários.
- Validação de chaves.
- Tratamento de valores ausentes.
- Identificação de registros inconsistentes.

### Carregamento

- Persistência no PostgreSQL.
- Controle de integridade referencial.
- Controle de transações.
- Implementação de commit e rollback.
- Atualização das estruturas analíticas.

---

## 8. Data Quality e integridade dos dados

O pipeline implementa mecanismos de validação antes
da disponibilização dos dados para consumo analítico.

| Validação | Objetivo |
|---|---|
| Chaves primárias | Garantir unicidade |
| Chaves estrangeiras | Garantir integridade referencial |
| Tipagem | Evitar inconsistências de formato |
| Valores ausentes | Identificar limitações dos dados |
| Granularidade | Prevenir multiplicação de registros |
| Conciliação financeira | Identificar divergências monetárias |
| Controle de transações | Evitar cargas parciais |

Os registros que não atendem às regras de validação
são direcionados para o diretório:

`data/rejeitados/`

Essa estratégia permite investigar inconsistências
e preservar a rastreabilidade do processamento.

O controle de qualidade considera a seguinte relação:

**Registros de entrada = Registros válidos + Registros rejeitados**

---

## 9. Desafio técnico — Duplicação de valores em JOINs

Um dos principais desafios do projeto foi garantir
a consistência dos indicadores financeiros durante
a integração entre pedidos, itens e pagamentos.

Um pedido pode possuir múltiplos itens e múltiplos
registros de pagamento.

Ao relacionar diretamente essas tabelas, pode ocorrer
uma multiplicação de registros.

### Exemplo demonstrativo

Considere um pedido contendo dois itens e dois
registros de pagamento.

| Indicador | JOIN direto | Pré-agregação |
|---|---:|---:|
| Valor dos itens | R$ 300,00 | R$ 150,00 |
| Valor dos pagamentos | R$ 300,00 | R$ 150,00 |
| Superestimação | 100% | 0% |

A solução adotada consiste em realizar agregações
independentes antes de integrar as tabelas.

### Exemplo simplificado em SQL

```sql
WITH itens AS (
    SELECT
        order_id,
        SUM(price) AS valor_itens,
        SUM(freight_value) AS valor_frete
    FROM order_items
    GROUP BY order_id
),

pagamentos AS (
    SELECT
        order_id,
        SUM(payment_value) AS valor_pago
    FROM payments
    GROUP BY order_id
)

SELECT
    o.order_id,
    i.valor_itens,
    i.valor_frete,
    p.valor_pago
FROM orders o

LEFT JOIN itens i
    ON o.order_id = i.order_id

LEFT JOIN pagamentos p
    ON o.order_id = p.order_id;
```

O exemplo utiliza nomes simplificados de tabelas.
A implementação do projeto está disponível nos
scripts SQL do repositório.

### Resultado da validação

| Métrica | Resultado |
|---|---:|
| Pedidos na Silver | 99.441 |
| Linhas na view analítica | 99.441 |
| Pedidos distintos na view | 99.441 |

A granularidade de um registro por pedido foi
preservada na camada analítica.

---

## 10. Análise exploratória e resultados

### 10.1 Distribuição geográfica das vendas

![Vendas por estado](relatorios/valor_itens_uf.png)

São Paulo apresentou 40.501 pedidos no recorte
comercial analisado, considerando pedidos entregues
com itens válidos.

A concentração geográfica das vendas permite
investigar oportunidades relacionadas à distribuição
de estoques, planejamento logístico e estratégias
comerciais regionais.

**Recomendação de negócio**

Avaliar a concentração de demanda em conjunto com
os custos de frete e os prazos de entrega antes
de definir estratégias de distribuição.

### 10.2 Evolução mensal dos valores comercializados

![Evolução mensal](relatorios/valor_itens_mensal.png)

A análise temporal permite acompanhar o comportamento
dos valores comercializados ao longo dos meses,
identificando períodos de crescimento e oscilações.

**Recomendação de negócio**

Investigar os períodos de maior demanda considerando
campanhas promocionais, sazonalidade e cobertura
temporal dos dados.

Meses incompletos devem ser identificados antes
de comparações de crescimento.

### 10.3 Desempenho logístico

![Atrasos por estado](relatorios/percentual_atraso.png)

Alagoas apresentou 85 entregas atrasadas entre
397 entregas com datas disponíveis, representando
21,41% do grupo analisado.

**Recomendação de negócio**

Investigar regiões com maior incidência de atrasos,
considerando volume de pedidos, rotas, transportadoras
e características geográficas.

As informações disponíveis não permitem estabelecer
isoladamente a causa dos atrasos.

### 10.4 Situação dos pedidos

Dos 99.441 pedidos processados, 96.478 apresentaram
status de entrega concluída, correspondendo a 97,02%.

Esse indicador permite acompanhar a distribuição
dos pedidos ao longo do processo operacional.

Entrega concluída e entrega dentro do prazo são
indicadores distintos.

### 10.5 Consistência financeira

Foram identificados:

- 775 pedidos sem itens associados.
- 1 pedido sem registro de pagamento associado.

Esses registros exigem análise contextual,
considerando o status dos pedidos e as regras
operacionais da base.

A ausência de registros associados não comprova,
por si só, uma falha financeira.

---

## 11. Estrutura do projeto

| Diretório ou arquivo | Responsabilidade |
|---|---|
| src/ | Scripts Python do pipeline |
| sql/ | Modelagem e consultas SQL |
| relatorios/ | Gráficos e resultados analíticos |
| data/rejeitados/ | Registros separados pelas validações |
| .env.example | Modelo de configuração |
| .gitignore | Regras de versionamento |
| requirements.txt | Dependências do projeto |

### Scripts principais

| Script | Responsabilidade |
|---|---|
| 01_obter_dados.py | Aquisição dos dados |
| 02_extrair.py | Extração e carga Raw |
| 03_transformar.py | Transformação e carga Silver |
| 04_atualizar_gold.py | Atualização da camada Gold |
| 05_analisar.py | Geração das análises |
| banco.py | Integração com PostgreSQL |
| config.py | Configurações |
| qualidade.py | Validações de dados |

---

## 12. Como executar o projeto

### Pré-requisitos

- Python
- PostgreSQL
- Git
- Acesso ao conjunto de dados da Olist no Kaggle

### Clonar o repositório

```bash
git clone https://github.com/KarinaSampaio/olist-ecommerce-data-pipeline.git

cd olist-ecommerce-data-pipeline
```

### Criar um ambiente virtual

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### Configurar o ambiente

Copie o arquivo `.env.example` para `.env`
e preencha os parâmetros de conexão com o PostgreSQL.

Não versione credenciais de acesso.

### Preparar o banco de dados

1. Conecte-se ao banco postgres.
2. Execute sql/00_criar_banco.sql com autocommit
   caso o banco aula_olist ainda não exista.
3. Conecte-se ao banco aula_olist.
4. Execute sql/01_modelo.sql.

### Executar o pipeline

```bash
python src/01_obter_dados.py --fonte kaggle
python src/02_extrair.py
python src/03_transformar.py
python src/04_atualizar_gold.py
python src/05_analisar.py
```

Caso o Kaggle solicite autenticação ou aceite
dos termos, utilize o mecanismo oficial da plataforma.

As cargas Raw e Silver utilizam substituição integral
dos dados em transações.

Utilize um banco dedicado ao projeto.

---

## 13. Limitações

- Utilização de dados históricos.
- Ausência de informações sobre custos operacionais.
- Escopo restrito a quatro tabelas da base original.
- Ausência de processamento incremental.
- Dependência da disponibilidade das fontes externas.
- Ausência de informações suficientes para determinar
  causalidade nos atrasos.

O valor comercializado dos itens não representa
o lucro líquido da operação.

---

## 14. Próximas evoluções

- [ ] Implementação de testes automatizados com Pytest.
- [ ] Containerização com Docker.
- [ ] Orquestração com Apache Airflow.
- [ ] Implementação de cargas incrementais.
- [ ] Integração com Power BI.
- [ ] Implementação de CI/CD com GitHub Actions.
- [ ] Desenvolvimento de modelo preditivo de atrasos.
- [ ] Monitoramento de qualidade dos dados.

---

## 15. Competências demonstradas

- Data Engineering
- Data Analytics
- Analytics Engineering
- ETL
- SQL
- Data Modeling
- Data Quality
- Exploratory Data Analysis
- Data Visualization
- Business Intelligence
- Python Programming
- Database Management
- Technical Documentation

---

## 16. Autora

### Karina Sampaio

Professora de Análise de Dados com Python no SENAI,
com formação em Ciência de Dados e Data Analytics
e graduação em andamento em Ciência da Computação.

Desenvolvimento de projetos envolvendo Engenharia
de Dados, Análise de Dados, Machine Learning,
estatística aplicada e inteligência de negócios.

**Tecnologias de interesse**

Python | SQL | PostgreSQL | MongoDB | Power BI |
BigQuery | dbt | Machine Learning

[GitHub](https://github.com/KarinaSampaio)
