import sqlite3

conexao = sqlite3.connect("Cassino/jogo.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS jogadores (
    id INTEGER PRIMARY KEY,
    moedas INTEGER
)""")

conexao.commit()
conexao.close()