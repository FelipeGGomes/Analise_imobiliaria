import sqlite3
import pandas as pd



print("Iniciando o tratamento dos dados...")

conn =sqlite3.connect('dados_imobiliarios.db')

df = pd.read_sql_query("SELECT * FROM arrendamento", conn)

print("Tratando os dados...")


df['preco'] = df['preco'].str.replace(' €', '', regex=False)
df['preco'] = pd.to_numeric(df['preco'], errors='coerce')


media_area = df['area'].mean()
df['area'] = df['area'].fillna(media_area)


df['preco'] = df['preco'].fillna(df.groupby(['bairro', 'tipologia'])['preco'].transform('mean'))
df = df.round({'preco':2, 'area':0})

print("Salvando os dados tratados no banco de dados...")

df.to_excel('dados_tratados.xlsx', index=False)

conn.close

print("Pipeline de tratamento de dados concluído!")