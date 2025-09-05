import os
os.system("cls")

numA = float(input('Informe um valor para "A": '))
numB = float(input('Informe um valor para "B": '))
numC = float(input('Informe um valor para "C": '))

soma = numA + numB

if soma == numC:
    print("\nA Soma de A + B é IGUAL a C")
elif soma < numC:
    print("\nA Soma de A + B é MENOR que C")
else:
    print("\nA Soma de A + B é MAIOR que C")