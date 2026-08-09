import sqlite3


def criar_usuario(telegram_id):
    conexao = sqlite3.connect("bot.db")

    conexao.execute(
        """
        INSERT OR IGNORE INTO users (telegram_id)
        VALUES (?)
        """,
        (telegram_id,)
    )

    conexao.commit()
    conexao.close()

def criar_tabela():
    conexao = sqlite3.connect("bot.db")

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS users (
            telegram_id INTEGER PRIMARY KEY,
            cidade TEXT,
            diario_ativo INTEGER DEFAULT 0,
            horario TEXT
        )
    """)

    conexao.commit()
    conexao.close()

def buscar_usuario(telegram_id):
    conexao = sqlite3.connect("bot.db")

    cursor = conexao.execute(
        """
        SELECT *
        FROM users
        WHERE telegram_id = ?
        """,
        (telegram_id,)
    )

    usuario = cursor.fetchone()

    conexao.close()

    return usuario

def salvar_cidade(telegram_id, cidade):
    conexao = sqlite3.connect("bot.db")

    conexao.execute(
        """
        UPDATE users
        SET cidade = ?
        WHERE telegram_id = ?
        """,
        (cidade, telegram_id)
    )

    conexao.commit()
    conexao.close()