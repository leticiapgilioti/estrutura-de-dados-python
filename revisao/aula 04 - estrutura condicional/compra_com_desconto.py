#Crie uma função calcular_desconto(valor_compra) que aplique descontos baseados no valor total:
#Se a compra for maior que R$ 500,00, dê 20% de desconto.
#Se for entre R$ 200,00 e R$ 500,00, dê 10% de desconto.
#Se for menor que R$ 200,00, não dê desconto (0%).
#Imprima o valor final da compra após o desconto.

valor_compra = float(input("Digite o valor da compra: "))

if valor_compra > 500:
    desconto = valor_compra * 0.8
    print(f"Você ganhou desconto de 20%. O valor total ficou: {desconto:.2f}")

elif 200 <= valor_compra <=500:
    desconto = valor_compra * 0.9
    print(f"Você ganhou desconto de 10%. O valor total ficou: {desconto:.2f}")
elif valor_compra < 200:
    print(f"O valor da compra deu {valor_compra:.2f}")