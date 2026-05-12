import pandas as pd
from pandasql import sqldf

# --- CONFIGURAÇÕES DE EXIBIÇÃO ---
# Ajustando para o Pandas mostrar todas as colunas no console sem省略 (os três pontinhos)
pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)

# --- CARREGAMENTO DOS DADOS ---
# Lendo os arquivos da ANP. Importante manter o 'low_memory=False' pelo volume de dados.
# O parâmetro 'r' antes do caminho evita problemas com as barras invertidas no Windows.
df1 = pd.read_csv(r"dados\ca-2024-02\Preços semestrais - AUTOMOTIVOS_2024.02.csv", sep=";", encoding="utf-8", low_memory=False)
df2 = pd.read_csv(r"dados\ca-2025-01\Preços semestrais - AUTOMOTIVOS_2025.01.csv", sep=";", encoding="utf-8", low_memory=False)

# Empilhando os dados de 2024 e 2025 em um único DataFrame
df = pd.concat([df1, df2], ignore_index=True)

# --- LIMPEZA E TRATAMENTO (DATA CLEANING) ---

# 1. Ajuste de Tipos: Transformando a data de texto para formato datetime real
df['Data da Coleta'] = pd.to_datetime(df['Data da Coleta'], dayfirst=True)

# 2. Ajuste de Tipos: O preço vem com vírgula do CSV (texto). Trocamos por ponto e viramos float para cálculo.
df['Valor de Venda'] = df['Valor de Venda'].str.replace(',', '.').astype(float)

# 3. Colunas irrelevantes: Removendo o que não vamos usar para aliviar a memória (quase 1M de linhas)
# A coluna 'Valor de Compra' estava 100% nula nos arquivos originais.
df = df.drop(columns=['Valor de Compra', 'CNPJ da Revenda', 'Nome da Rua', 'Numero Rua', 'Complemento', 'Cep', 'Bairro'])

# 4. Padronização: Tirando espaços em branco e deixando tudo em maiúsculo para não duplicar cidades/bandeiras
df['Municipio'] = df['Municipio'].str.strip().str.upper()
df['Bandeira'] = df['Bandeira'].str.strip().str.upper()
df['Produto'] = df['Produto'].str.strip().str.upper()

# 5. Integridade: Removendo linhas duplicadas e garantindo que não existam registros sem preço ou produto
df = df.drop_duplicates()
df = df.dropna(subset=['Valor de Venda', 'Produto'])

# --- CONSULTAS SQL ---
# Setup para usar sintaxe SQL caso seja necessário fazer queries complexas
pysqldf = lambda q: sqldf(q, globals())

# --- VERIFICAÇÃO FINAL ---
# Checkpoint para validar se o volume de dados e as colunas estão condizentes com o esperado
print("Colunas restantes:", df.columns)
print("Volume final de dados (linhas, colunas):", df.shape)
print(df.head())

# --- EXPORTAÇÃO DOS DADOS LIMPOS ---
# Salvando em formato Parquet para manter a integridade dos tipos de dados
# O arquivo ficará bem menor que o CSV original e carregará muito mais rápido
df.to_parquet(r"dados\df_combustiveis_limpo.parquet", index=False)

print("Arquivo salvo com sucesso em: dados\df_combustiveis_limpo.parquet")