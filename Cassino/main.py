import random
import string
import os
import Inventário
from Slots import roleta
from Slots import aposta

while True:
    roleta()
    if aposta > Inventário.moedas:
        print("Você não tem moedas suficientes para essa aposta.")
        break
    continuar = input("\nDeseja jogar novamente? (s/n): ").lower()
    if continuar != "s":
        break