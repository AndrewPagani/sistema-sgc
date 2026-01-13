import sqlite3

conn = sqlite3.connect('dados/unidades.db')
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS unidades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL
    )
""")

nome = input('Nome: ').strip().lower()

cursor.execute("""
    INSERT OR IGNORE INTO unidades (nome)
    VALUES (?)
""", (nome,))

conn.commit()
conn.close()
print('Unidade cadastrada com sucesso!')