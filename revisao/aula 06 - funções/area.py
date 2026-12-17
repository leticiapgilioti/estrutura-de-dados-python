largura = float(input("Digite a largura da area: "))
comprimento = float(input("Digite o comprimento da area: "))

def area(largura, comprimento):
    area_total = largura * comprimento
    return area_total

resultado = area(largura, comprimento)
print(resultado)