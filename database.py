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