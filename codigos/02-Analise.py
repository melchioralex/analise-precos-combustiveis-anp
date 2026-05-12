import pandas as pd
import duckdb
import os

# Descobre o caminho da pasta onde este script (02-Analise.py) está salvo
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
caminho_sql = os.path.join(diretorio_atual, 'Consultas.sql')

# 1. Carrega o parquet (ajuste o caminho se necessário)
df = pd.read_parquet(r"dados\df_combustiveis_limpo.parquet")

# 2. Abre o arquivo .sql usando o caminho dinâmico
with open(caminho_sql, 'r', encoding='utf-8') as f:
    query_sql = f.read()

# 3. Executa
df_resultado = duckdb.query(query_sql).to_df()
print(df_resultado)

# Exporta o resultado da query para um arquivo .xlsx
df_resultado.to_excel(r"dados\resultado_analise_bandeiras.xlsx", index=False)

print("Relatório exportado com sucesso!")