import random
import string
import os
import Inventário
import sqlite3
import main

num1 = 0
num2 = 0
num3 = 0
multiplicador = 1
ganho = 0

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

def salvar_moedas():
    main.cursor.execute(
        "UPDATE jogadores SET moedas = ? WHERE id = 1",
        (Inventário.moedas,)
    )
    main.conexao.commit()

def roleta():
    global num1, num2, num3, multiplicador, ganho

    multiplicador = 1
    vezes = int(input("Quantas vezes você quer girar a roleta?"))
    aposta = int(input("Quanto você quer apostar?"))
    cls()
    for i in range(vezes):
        num1 = random.randint(1, 9)
        num2 = random.randint(1, 9)
        num3 = random.randint(1, 9)
        print(f" {num1 - 1} | {num2 - 1} | {num3 - 1} \n {num1} | {num2} | {num3} \n {num1 + 1} | {num2 + 1} | {num3 + 1}")
        Inventário.moedas -= aposta
        multiplicador += 1
        cls()
        if aposta > Inventário.moedas:
            print("Você não tem moedas suficientes para essa aposta.")
            break
    print(f" {num1 - 1} | {num2 - 1} | {num3 - 1} \n {num1} | {num2} | {num3} \n {num1 + 1} | {num2 + 1} | {num3 + 1}")
    if num1 == num2 == num3:
        multiplicador = 100
        print("JACKPOT")
        Inventário.moedas += aposta * (num1 * multiplicador * num2 * num3)
        print(f"Você ganhou {aposta * (num1 * multiplicador * num2 * num3)} moedas!")
    else:
        Inventário.moedas += aposta * multiplicador
        print(f"Você ganhou {aposta * multiplicador} moedas!")

    salvar_moedas()
    print(f"Você agora tem {Inventário.moedas} moedas.")