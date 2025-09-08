import os
os.system("cls")

litros = int(input("Informe a quantidade de litros: "))
while True:
    combustivel = input("Informe qual o tipo de Combustível (A-Álcool ou G-Gasolina): ").strip().upper()

    if combustivel in ["A","G"]:
        break
    print("\nOperação inválida! Por favor, escolha novamente.")

match combustivel:
    case "A":
        preco = 3.79
        if litros <= 25:
            desconto = 0.10
        else:
            desconto = 0.20

    case "G":
        preco = 6.59
        if litros <= 25:
            desconto = 0.15
        else:
            desconto = 0.30

total = litros * preco
valorFinal = total - (total * desconto)

print(f'''
Tipo de Combustível: {combustivel}
Litros: {litros}
Preço por litro: R$ {preco:.2f}
Valor sem desconto: R$ {total:.2f}
Valor final com desconto: R$ {valorFinal:.2f}
''')
