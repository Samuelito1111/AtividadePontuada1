import os
os.system("cls")

morango = int(input("Informe quantos Kg de Morangos você pegou (somente o valor inteiro): "))
maca = int(input("Informe quantos Kg de Maçãs você pegou (somente o valor inteiro): "))

quantidadeMaca = maca
quantidadeMorango = morango

quantidadeTotal = quantidadeMaca + quantidadeMorango

if morango <= 5:
    valorMorango = 2.50 * morango
else:
    valorMorango = 2.20 * morango

if maca <= 5:
    valorMaca = 1.80 * maca
else:
    valorMaca = 1.50 * maca

compra = valorMaca + valorMorango

if quantidadeTotal >= 10 or compra > 15:
    desconto = compra * 0.10
    compraDesconto = compra - desconto

    print(f'''\n
Quantidade de Morangos: {morango}Kg
Quantidade de Maçãs: {maca}Kg
Quantidade Total: {quantidadeTotal}Kg

Valor dos Moragos: R${valorMorango}
Valor das Maçãs: R${valorMaca}
Valor da Compra: R${compra}
Valor do Desconto: R${desconto}
Valor Final: R${compraDesconto}
''')
else:
    print(f'''\n
Quantidade de Morangos: {morango}Kg
Quantidade de Maçãs: {maca}Kg
Quantidade Total: {quantidadeTotal}Kg

Valor dos Moragos: R${valorMorango}
Valor das Maçãs: R${valorMaca}
Valor Final: R${compra}
''')