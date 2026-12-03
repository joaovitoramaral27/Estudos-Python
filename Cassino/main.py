import random
import string
import os
import Inventário
from Slots import roleta

while True:
    roleta()
    continuar = input("\nDeseja jogar novamente? (s/n): ").lower()
    if continuar != "s":
        break