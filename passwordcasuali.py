import random

caratteri = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
lenght = int(input('quanti caratteri vuoi avere?'))

password = ""

for i in range(lenght):
    password += random.choice(caratteri)

print("ecco la tua password:" , password)
