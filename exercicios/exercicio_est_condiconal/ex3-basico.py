valor_compra = float(input("Digite o valor total da compra: "))

if valor_compra > 100:
    desconto = valor_compra * 0.1
    valor_final = valor_compra - desconto
    print (valor_final)

else:
    desconto = valor_compra *0.05
    valor_final = valor_compra - desconto
    print(valor_final)