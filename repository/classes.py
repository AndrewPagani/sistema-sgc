import sqlite3
from repository.membros import get_id_membro
def CadastroClass():
    conn = sqlite3.connect('dados/sgc.db')
    cursor = conn.cursor()

    membro = input('Membro: ').strip().lower()
    membro_id = get_id_membro(membro)
    if not membro_id:
        print('Membro nao encontrado.')
        return
    
    classe = input('Classe: ').strip().lower()

    cursor.execute("""
                INSERT INTO classes (membro, classe)
                VALUES (?,?)
    """, (membro, classe,))

    conn.commit()
    conn.close()
    print('Classe adicionada ao membro com sucesso!')

def ListClass():
    conn = sqlite3.connect('dados/sgc.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM classes")
    dados = cursor.fetchall()

    for linha in dados:
        print('')
        print(linha)

    conn.close()