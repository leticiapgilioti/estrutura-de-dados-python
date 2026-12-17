#Defina duas variáveis: valor_compra = 250 e frete = 0.
#Se valor_compra > 300, o desconto é de 15% e o frete é grátis (frete = 0).
#Se valor_compra estiver entre 100 e 300, o desconto é de 5% e o frete custa 15.
#Se valor_compra < 100, não há desconto e o frete custa 25.
#Ao final, calcule valor_final = (valor_com_desconto + frete) e imprima.

valor_compra = 250
frete = 0

if valor_compra > 300:
    desconto = valor_compra * 0.85
    print(f"Valor da total da compra deu: {desconto:.2f}. E você recebeu frete grátis!")

elif 100 <= valor_compra <=300:
    frete = 15
    desconto = valor_compra * 0.95
    valor_total = desconto + frete
    print(f"O valor total deu {valor_total:.2f}. A taxa de frete é 15.00 e já está incluso no valor total.")