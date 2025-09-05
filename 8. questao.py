import os
os.system("cls")

while True:
    cor = input("Informe a cor do CD (Verde, Azul, Amarelo ou Vermelho): ").strip().upper()

    if cor in ["VERDE","AZUL","AMARELO","VERMELHO"]:
        break
    print("\nOperação inválida! Por favor, escolha novamente.")

print("")


match cor:
    case "VERDE":
        cd = 10
        print(f"O valor do CD é: R${cd}")
    case "AZUL":
        cd = 20
        print(f"O valor do CD é: R${cd}")
    case "AMARELO":
        cd = 30
        print(f"O valor do CD é: R${cd}")
    case "VEREMLHO":
        cd = 40
        print(f"O valor do CD é: R${cd}")
