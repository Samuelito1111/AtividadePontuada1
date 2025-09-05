import os
os.system("cls")

numA = int(input("Informe um número inteiro para A: "))
numB = int(input("Informe um número inteiro para B: "))

while True:
    operacao = input("Informe qual operação deseja executar (+,-,*,/): ")

    if operacao in ["+","-","*","/"]:
        break
    print("\nOperação inválida! Por favor, escolha novamente.")

print("")

match operacao:
    case "+":
        soma = numA + numB
        print(f"A soma de A e B é: {soma}")
    case "-":
        subtra = numA - numB
        print(f"A subtração de A e B é: {subtra}")
    case "*":
        produto = numA * numB
        print(f"O produto de A e B é: {produto}")
    case "/":
        divisao = numA / numB
        print(f"A divisão de A e B é: {divisao}")

