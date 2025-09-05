import os
os.system("cls")

nota1 = float(input("Informe a primeira nota: "))
nota2 = float(input("Informe a segunda nota: "))

media = (nota1 + nota2)/2

if media >= 6:
    print(f'''
=========== Boletim ============
|1° Nota: {nota1:.2f}          |
|2° Nota: {nota2:.2f}          |
|Média: {media:.2f}            |
|Situação: Aprovado! PARABÉNS! |
================================
''')
elif media > 4:
    print(f'''
=========== Boletim ============
|1° Nota: {nota1:.2f}          |
|2° Nota: {nota2:.2f}          |
|Média: {media:.2f}            |
|Situação: Recuperação!        |
================================
''')
else:
    print(f'''
=========== Boletim ============
|1° Nota: {nota1:.2f}          |
|2° Nota: {nota2:.2f}          |
|Média: {media:.2f}            |
|Situação: Reprovado           |
================================
''')