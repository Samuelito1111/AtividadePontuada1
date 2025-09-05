import os
os.system("cls")

litros = int(input("Informe a quantidade de litros: "))
while True:
    combustivel = input("Informe qual o tipo de Combustível (A-Álcool ou G-Gasolina):").strip().upper()

    if combustivel in ["A","G"]:
        break
    print("\nOperação inválida! Por favor, escolha novamente.")

match combustivel:
    case "A":
        alcool = 3.79
        if litros <= 25:
            desconto = alcool * 0.10
            valorFinal = alcool - desconto
        else:
            desconto = alcool * 0.20
            valorFinal = alcool - desconto
        
        print(f'''
Tipo de Combustível: {combustivel}
Valor Total
''')
    case "G":
        gasolina = 6.59
        if litros <= 25:
            desconto = gasolina * 0.10
            valorFinal = gasolina - desconto
        else:
            desconto = gasolina * 0.20
            valorFinal = gasolina - desconto
        
        print(f'''
Tipo de Combustível: {combustivel}
Valor Total
''')