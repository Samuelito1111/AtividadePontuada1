import os
os.system("cls")

nome = input("Informe seu Nome: ")
sexo = input("Informe seu Sexo Biológico(M = Masculino/F = Feminino): ").strip().upper()
estadoCivil = input("Informe seu Estado Civil(Ex: Casado, Solteiro, etc): ").strip().upper()

if sexo == "F" and estadoCivil == "CASADA":
    anosCasada = int(input("Informe quantos anos tem de matrimonio, números somente: "))
    print(f"\nNome: {nome}")
    print(f"Sexo: {sexo}")
    print(f"Estado Civil: {estadoCivil}")
    print(f"Tempo de Matrimonio: {anosCasada}")
else:
    print(f"\nNome: {nome}")
    print(f"Sexo: {sexo}")
    print(f"Estado Civil: {estadoCivil}")