##Registro de Compras de um Mercado


Produtos_do_Mercado = []
valor_total = 0.0

numero_produtos = int(input("Quantos produtos você quer registrar?: "))

for i in range(numero_produtos):
    Nome = input("Nome do produto: ")
    Preco = float(input("Preço da unidade: "))
    Quantidade = int(input("Quantidade: "))

    subtotal = Preco * Quantidade


    valor_total += subtotal


    Produtos_do_Mercado.append(f"{Nome}  R$ {subtotal}")



forma_pagamento = int(input("Forma de pagamento (1 = à vista, 2 = cartão de crédito): "))


valor_do_desconto = 0.0

if forma_pagamento == 1:
    if valor_total > 200:
        valor_do_desconto = valor_total * 0.15
    elif valor_total >= 100:
        valor_do_desconto = valor_total * 0.10
    else:
        valor_do_desconto = 0.0
else:
    valor_do_desconto = 0.0

valor_final = valor_total - valor_do_desconto

print("Relatório de compra")

for produto in Produtos_do_Mercado:
    print(produto)

print(f"Total antes do desconto: R$ {valor_total:.2f}")
print(f"Valor do desconto: R$ {valor_do_desconto:.2f}")
print(f"Total a pagar: R$ {valor_final:.2f}")
