import sqlite3

conn = sqlite3.connect('dados/membros.db')
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS membros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT UNIQUE NOT NULL,
        idade INTEGER NOT NULL,
        classe TEXT,
        unidade INTEGER NOT NULL,
        cargo TEXT
    )
""")

nome = input('Nome: ').strip()
idade = int(input('Idade: '))
unidade = input('Unidade: ').strip().lower()
classe = input('Classe: ').strip()
cargo = input('Cargo: ').strip()

cursor.execute("""
    INSERT INTO membros (nome, idade, classe, unidade, cargo)
    VALUES (?,?,?,?,?)
""", (nome, idade, classe, unidade, cargo))

conn.commit()
conn.close()
print('Membro cadastrado com sucesso!')