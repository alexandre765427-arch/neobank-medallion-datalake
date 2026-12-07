Com muito orgulho quero compartilhar meu projeto Neobank, onde é simulado dados de transações bancárias.
## Tecnologias Utilizadas
* **Linguagem & Processamento:** Python, Pandas, PyArrow, Boto3 (AWS SDK)
* **Armazenamento & Formato:** Amazon S3, Apache Parquet
* **Catálogo & Governança:** AWS Glue Data Catalog, AWS Glue Crawler, IAM
* **Analytics & SQL:** Amazon Athena (Engine v3, CTAS)

## Decisões Técnicas e Otimização
* **Padronização e Qualidade (Camada Silver):** Remoção de duplicatas, filtragem de transações inválidas (`amount > 0`) e padronização de colunas para `snake_case`.
* **Formato Colunar (Apache Parquet):** Conversão da base bruta (~400 MB em CSV) para Parquet comprimido, permitindo que o Amazon Athena leia apenas as colunas necessárias por consulta e reduza drasticamente o volume de dados escaneados (*Data Scanned*).
* **Catalogação Automatizada (IaC via SDK):** Criação programática do banco de dados (`neobank_v2_db`) e disparo do Glue Crawler via script Python com `boto3`.
* **Agregação Analítica (Camada Gold):** Construção da tabela `gold_resumo_fraude` via `CTAS` (*Create Table As Select*), entregando métricas consolidadas em milissegundos para consumo de BI.

## Principais Insights de Negócio
A consolidação da camada Gold revelou que **100% das fraudes registradas ocorrem exclusivamente nas operações de `TRANSFER` e `CASH_OUT`**, apresentando ticket médio significativamente superior ao das transações legítimas.

## Estrutura do Repositório
* `neobank.py`: Script de ingestão, limpeza de dados e conversão para Parquet na camada Silver.
* `glue_catalog.py`: Automação via `boto3` para criação do banco de dados e execução do AWS Glue Crawler.
* `gold_resumo_fraude.sql`: Query CTAS executada no Amazon Athena para geração da tabela Gold.
* `requirements.txt`: Dependências Python do projeto.
