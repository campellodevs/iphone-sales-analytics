📊 iPhone Sales Analytics Dashboard

Projeto de análise de dados inspirado em demandas reais do mercado, utilizando Python para ETL, SQL para consultas analíticas e Power BI para construção de dashboards executivos e acompanhamento de KPIs comerciais.

🚀 Objetivo do Projeto

O objetivo deste projeto foi simular o fluxo completo de uma área de dados dentro de uma empresa de varejo/e-commerce, passando por:

Extração e tratamento de dados (ETL)
Criação de pipeline analítico
Análise exploratória (EDA)
Consultas SQL
Modelagem de dados
Construção de métricas com DAX
Desenvolvimento de dashboard executivo no Power BI

A proposta central do dashboard é comparar o desempenho das vendas de fevereiro em relação aos demais períodos, gerando insights estratégicos sobre faturamento, produtos e comportamento de vendas.

🧠 Tecnologias Utilizadas
🐍 Python
Pandas
Matplotlib
Seaborn
SQLAlchemy
🏢 Banco de Dados
SQLite
SQL
📊 Business Intelligence
Power BI
Power Query
DAX
🌊 Fluxo do Projeto
Dataset bruto (Kaggle)
↓
ETL em Python
↓
Tratamento e padronização
↓
Exportação CSV clean
↓
Banco SQLite
↓
Queries SQL
↓
Power BI + DAX
↓
Dashboard executivo
⚙️ Processo de ETL

O pipeline desenvolvido em Python realiza:

Padronização de colunas
Conversão de tipos de dados
Tratamento de datas
Remoção de registros inválidos
Remoção de duplicidades
Criação de colunas analíticas
Geração de relatórios automatizados
Exportação para CSV e SQLite
📈 KPIs Desenvolvidos
Receita Total
Receita de Fevereiro
Participação de Fevereiro
Ticket Médio
Total de Pedidos
Quantidade Vendida
🧠 Análises Realizadas
Comparativo entre Fevereiro e outros meses
Receita por país
Modelos de iPhone mais vendidos
Métodos de pagamento mais utilizados
Evolução temporal das vendas
Participação percentual de períodos
🏢 Modelagem de Dados

Foi criada uma estrutura de modelagem com:

Tabela fato de vendas
Tabela calendário
Relacionamentos 1:N
Medidas DAX
Colunas calculadas
💻 Queries SQL

Exemplos de consultas utilizadas:

SELECT
    country,
    SUM(total_revenue) AS revenue
FROM sales
GROUP BY country
ORDER BY revenue DESC;
SELECT
    iphone_model,
    SUM(quantity) AS total_sold
FROM sales
GROUP BY iphone_model
ORDER BY total_sold DESC;
📊 Dashboard

O dashboard foi desenvolvido com foco em:

visual clean
storytelling executivo
comparação temporal
análise comercial
Principais recursos:
Cards de KPI
Comparações entre períodos
Visualização geográfica
Filtros interativos
Análises por produto e receita
🧠 Principais Aprendizados

Durante o desenvolvimento deste projeto, aprofundei conhecimentos em:

ETL e pipelines de dados
Estruturação analítica
SQL aplicado a negócios
DAX e modelagem no Power BI
Storytelling com dados
Construção de dashboards executivos
📂 Estrutura do Projeto
iphone-sales-analysis/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── reports/
│
├── notebooks/
│   └── exploratory_analysis.ipynb
│
├── src/
│   └── etl.py
│
├── dashboard/
│   └── iphone_sales_dashboard.pbix
│
├── requirements.txt
│
└── README.md
📌 Dataset

Dataset utilizado:

iPhone Sales Dataset (Kaggle)
👨‍💻 Autor

Lucca Campello
Software Engineering Student | Data Analytics & BI Enthusiast

🔗 Contato
LinkedIn: https://www.linkedin.com/in/lucca-campello/
GitHub: https://github.com/campellodevs