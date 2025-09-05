import os
os.system("cls")

nome = input("Informe o nome do produto: ")
quantidade = int(input("Informe a quantidade de unidades do produto: "))
preco = float(input("Informe o preço do produto: "))

total = quantidade * preco

if quantidade <= 5:
    desconto = preco * 0.02
    precoTotal = preco - desconto

    print(f'''
Nome do Produto: {nome}
Quantidade: {quantidade}
Preço Unitário: R${preco}
Desconto: R${desconto}
Total a Pagar: R${precoTotal}
''')
elif quantidade > 5 and quantidade <= 10:
    desconto = preco * 0.03
    precoTotal = preco - desconto

    print(f'''
Nome do Produto: {nome}
Quantidade: {quantidade}
Preço Unitário: R${preco}
Desconto: R${desconto}
Total a Pagar: R${precoTotal}
''')
else:
    desconto = preco * 0.05
    precoTotal = preco - desconto

    print(f'''
Nome do Produto: {nome}
Quantidade: {quantidade}
Preço Unitário: R${preco}
Desconto: R${desconto}
Total a Pagar: R${precoTotal}
''')