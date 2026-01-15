# funções de acesso a dados de membros - CRUD - Create, Read, Update, Delete
import sqlite3
from repository.unidades import get_unity

def CadastroMembros():
    conn = sqlite3.connect('dados/sgc.db')
    cursor = conn.cursor()
    nome = input('Nome: ').strip().lower()

    membro_id = get_id_membro(nome)
    if membro_id != None:
        print('Membro já cadastrado.')
        return
    
    idade = int(input('Idade: '))

    unidade = input('Unidade: ').strip().lower()
    if get_unity(unidade) == None:
        print('Unidade nao encontrada.')
        return
    
    classe = input('Classe: ').strip()
    cargo = input('Cargo: ').strip()

    cursor.execute("""
        INSERT INTO membros (nome, idade, classe, unidade, cargo)
        VALUES (?,?,?,?,?)
    """, (nome, idade, classe, unidade, cargo))

    conn.commit()
    conn.close()
    print('Membro cadastrado com sucesso!')

def ListMembros():
    conn = sqlite3.connect('dados/sgc.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM membros")
    dados = cursor.fetchall()

    for linha in dados:
        print('')
        print(linha)

    conn.close()

def get_id_membro(nome):
    conn = sqlite3.connect('dados/sgc.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT id FROM membros WHERE nome = ?", (nome,))
    resultado = cursor.fetchone()
    if resultado:
        return resultado[0]
    else:
        return None
