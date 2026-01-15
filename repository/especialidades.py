import sqlite3
conn = sqlite3.connect('dados/sgc.db')
from repository.membros import get_id_membro

cursor = conn.cursor()
def CadastroEsp():
    membro = input('Membro: ').strip().lower()
    membro_id = get_id_membro(membro)
    if not membro_id:
        print('Membro nao encontrado.')
        return
    especialidade = input('Especialidade: ').strip().lower()

    cursor.execute("""
                INSERT INTO especialidades (membro, especialidade)
                VALUES (?,?)
    """, (membro, especialidade,))

    conn.commit()
    conn.close()
    print('Especialidade adicionada ao membro com sucesso!')

def ListEspec():
    cursor.execute("SELECT * FROM especialidades")
    dados = cursor.fetchall()

    for linha in dados:
     print('   ')
     print(linha)

    conn.close()
