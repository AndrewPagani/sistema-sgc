def CadastroMembros():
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

    nome = input('Nome: ').strip().capitalize()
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

def CadastroUnidades():
    import sqlite3

    conn = sqlite3.connect('dados/unidades.db')
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS unidades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        )
    """)

    nome = input('Nome: ').strip().capitalize()

    cursor.execute("""
        INSERT OR IGNORE INTO unidades (nome)
        VALUES (?)
    """, (nome,))

    conn.commit()
    conn.close()
    print('Unidade cadastrada com sucesso!')

def CadastroClass():
    import sqlite3

    conn = sqlite3.connect('dados/classes.db')
    cursor = conn.cursor()

    cursor.execute("""
                CREATE TABLE IF NOT EXISTS classes(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                membro TEXT NOT NULL,
                classe TEXT NOT NULL
                )
    """)

    membro = input('Membro: ').strip().lower()
    classe = input('Classe: ').strip().lower()

    cursor.execute("""
                INSERT INTO classes (membro, classe)
                VALUES (?,?)
    """, (membro, classe,))

    conn.commit()
    conn.close()
    print('Classe adicionada ao membro com sucesso!')

def CadastroEsp():
    import sqlite3

    conn = sqlite3.connect('dados/especialidades.db')
    cursor = conn.cursor()

    cursor.execute("""
                CREATE TABLE IF NOT EXISTS especialidades(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                membro TEXT NOT NULL,
                especialidade TEXT NOT NULL
                )
    """)

    membro = input('Membro: ').strip().capitalize()
    especialidade = input('Especialidade: ').strip().capitalize()

    cursor.execute("""
                INSERT INTO especialidades (membro, especialidade)
                VALUES (?,?)
    """, (membro, especialidade,))

    conn.commit()
    conn.close()
    print('Especialidade adicionada ao membro com sucesso!')

