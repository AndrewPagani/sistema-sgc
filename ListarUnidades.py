import sqlite3

conn = sqlite3.connect('dados/unidades.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM unidades")
dados = cursor.fetchall()

for linha in dados:
    print(linha)

conn.close()