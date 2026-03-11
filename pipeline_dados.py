import sqlite3
import pandas as pd
import random
import numpy as np


print("Iniciando o pipeline de dados...")

bairros_coimbra = ['Celas', 'Norton de Matos', 'Santa Clara', 'Baixa', 
    'Solum', "Santo António dos Olivais", "São Martinho do Bispo", 
    "Taveiro", "Torres do Mondego", "Vila Franca de Xira",
]

tipologias = ['T1', 'T2', 'T3', 'T0']


dados_sujos = []

for i in range(2000):
    bairro = random.choice(bairros_coimbra)
    
    tipologia = random.choice(tipologias) 
    
    preco = random.randint(400, 1500)
    if random.random() < 0.1: 
        preco = f"{preco} €"
    if random.random() < 0.05: 
        preco = None
            
    area = random.randint(30, 120)
    if random.random() < 0.05:
        area = np.nan
        
    dados_sujos.append((i+1, bairro, tipologia, preco, area))



print("Criando o banco de dados SQLite e inserindo os dados sujos...")


conn = sqlite3.connect('dados_imobiliarios.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS arrendamento (
    id INTEGER PRIMARY KEY,
    bairro TEXT,
    tipologia TEXT,
    preco TEXT,
    area REAL
)
''')

cursor.execute('DELETE FROM arrendamento')

cursor.executemany('INSERT INTO arrendamento VALUES (?, ?, ?, ?, ?)', dados_sujos)
conn.commit()






