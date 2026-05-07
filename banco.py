import sqlite3


# =========================
# CONEXÃO COM O BANCO
# =========================
def conectar_banco():
    conexao = sqlite3.connect("usuarios.db", timeout=10)
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        idade INTEGER NOT NULL,
        email TEXT NOT NULL,
        telefone TEXT NOT NULL
    )
    """)

    conexao.commit()
    return conexao, cursor
