# Monitoramento de Preços de Combustíveis - ANP (2024-2025)

## 📌 Sobre o Projeto
Este projeto realiza a análise exploratória e o monitoramento dos preços de combustíveis automotivos no Brasil. Utilizando dados abertos da ANP, o foco é entender as variações de preços entre diferentes bandeiras e regiões, comparando o segundo semestre de 2024 com o início de 2025.

> **Status do Projeto:** 🛠️ Em desenvolvimento (Finalizando análises SQL).

## 🛠️ Tecnologias Utilizadas
*   **Python 3.13**: Linguagem base para automação e scripts.
*   **Pandas**: Manipulação, limpeza e tratamento dos dados (ETL).
*   **DuckDB**: Motor de busca SQL de alta performance para análise de grandes volumes de dados.
*   **Parquet**: Formato de armazenamento colunar para otimização de performance e memória.

## 📂 Estrutura do Repositório
*   `codigos/01-ColetaeLimpeza.py`: Script de ETL que processa os dados brutos e gera a base tratada.
*   `codigos/02-Analise.py`: Script que integra as queries SQL com o ambiente Python.
*   `codigos/Consultas.sql`: Arquivo centralizador das inteligências de negócio (médias, medianas e rankings).

## 📊 Análises em Andamento
Atualmente, o projeto foca em responder:
1.  Qual a variação real do preço médio por tipo de combustível em 2025?
2.  Existe uma discrepância significativa entre a Média e a Mediana (detecção de outliers)?
3.  Quais as cidades com os combustíveis mais caros por estado?

---

## 🤝 Networking e Colaboração
Este projeto faz parte do meu portfólio como **Cientista de Dados** e graduando em **Estatística (UNESP)**. 

Ainda estou refinando as conclusões e as consultas SQL. Se você tiver sugestões de novas análises, insights sobre os dados ou quiser trocar figurinhas sobre projetos de análise de dados, sinta-se à vontade para entrar em contato!

📧 **E-mail:** [alexmelchiorc@gmail.com](mailto:alexmelchiorc@gmail.com)
🔗 **GitHub:** [Álex da Estatística](https://github.com/seu-usuario)

---
*Projeto desenvolvido por Álex - Focado em Data Science e Estatística.*