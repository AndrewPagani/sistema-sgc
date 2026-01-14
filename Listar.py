import sqlite3
def ListMembros():
    conn = sqlite3.connect('dados/membros.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM membros")
    dados = cursor.fetchall()

    for linha in dados:
        print('')
        print(linha)

    conn.close()
def ListUnidades():
    conn = sqlite3.connect('dados/unidades.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM unidades")
    dados = cursor.fetchall()

    for linha in dados:
     print('   ')
     print(linha)

    conn.close()
def ListClass():
    conn = sqlite3.connect('dados/classes.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM classes")
    dados = cursor.fetchall()

    for linha in dados:
        print('')
        print(linha)

    conn.close()
def ListEspec():
    conn = sqlite3.connect('dados/especialidades.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM especialidades")
    dados = cursor.fetchall()

    for linha in dados:
     print('   ')
     print(linha)

    conn.close()
