import sqlite3
def CadastroUnidades():
    conn = sqlite3.connect('dados/sgc.db')
    cursor = conn.cursor()
    nome = input('Nome: ').strip().lower()
    if get_unity(nome) != None:
        print('Unidade já cadastrada.')
        return
    cursor.execute("""
        INSERT OR IGNORE INTO unidades (nome)
        VALUES (?)
    """, (nome,))

    conn.commit()
    conn.close()
    print('Unidade cadastrada com sucesso!')

def ListUnidades():
    conn = sqlite3.connect('dados/sgc.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM unidades")
    dados = cursor.fetchall()

    for linha in dados:
        print('   ')
        print(linha)
    conn.close()

def get_unity(unidade):
    conn = sqlite3.connect('dados/sgc.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM unidades WHERE nome = ?", (unidade,))
    resultado = cursor.fetchone()
    if resultado:
        return resultado[0]
    else:
        return None