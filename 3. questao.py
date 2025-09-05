import os
os.system("cls")

numA = int(input('Informe um valor inteiro para "A": '))
numB = int(input('Informe um valor inteiro para "B": '))

if numA == numB:
    operacaoC = numA + numB

    print(f'\nA SOMA de A e B é = {operacaoC}')
else:
    operacaoC = numA * numB

    print(f'\nO PRODUTO de A e B é = {operacaoC}')