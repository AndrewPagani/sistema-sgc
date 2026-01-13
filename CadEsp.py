import sqlite3

conn = sqlite3.connect('dados/especialidades.db')
cursos = conn.cursor()

cursos.execute("""
               CREATE TABLE IF NOT EXISTS especialidades(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               membro TEXT NOT NULL,
               especialidade TEXT UNIQUE NOT NULL
               )
""")

membro = input('Membro: ').strip().lower()
especialidade = input('Especialidade: ').strip().capitalize()

cursos.execute("""
               INSERT INTO especialidades (membro, especialidade)
               VALUES (?,?)
""", (membro, especialidade,))

conn.commit()
conn.close()
print('Especialidade adicionada ao membro com sucesso!')