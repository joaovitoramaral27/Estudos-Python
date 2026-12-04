import random
import string
import os
import Inventário
from Slots import roleta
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

while True:
    roleta()
    continuar = input("\nDeseja jogar novamente? (s/n): ").lower()
    if continuar != "s":
        break