import sqlite3

conn = sqlite3.connect('dados/membros.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM membros")
dados = cursor.fetchall()

for linha in dados:
    print(linha)

conn.close()