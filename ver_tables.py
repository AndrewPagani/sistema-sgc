def Ver_tables():
    import sqlite3
    conn = sqlite3.connect('dados/sgc.db')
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
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS unidades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT UNIQUE NOT NULL
            )
        """)
    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS classes(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    membro TEXT NOT NULL,
                    classe TEXT NOT NULL
                    )
        """)
    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS especialidades(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    membro TEXT NOT NULL,
                    especialidade TEXT NOT NULL
                    )
        """)