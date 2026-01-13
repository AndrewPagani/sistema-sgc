import sqlite3

conn = sqlite3.connect('dados/classes.db')
cursos = conn.cursor()

cursos.execute("""
               CREATE TABLE IF NOT EXISTS classes(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               membro TEXT NOT NULL,
               classe TEXT UNIQUE NOT NULL
               )
""")

membro = input('Membro: ').strip().lower()
classe = input('Classe: ').strip().capitalize()

cursos.execute("""
               INSERT INTO classes (membro, classe)
               VALUES (?,?)
""", (membro, classe,))

conn.commit()
conn.close()
print('Classe adicionada ao membro com sucesso!')