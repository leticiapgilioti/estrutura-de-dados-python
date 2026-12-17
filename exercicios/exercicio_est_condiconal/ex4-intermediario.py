l1 = float(input("Digite o valor de um lado do triangulo: "))
l2 = float(input("Digite o valor de um lado triangulo: "))
l3 = float(input("Digite o valor de um lado triangulo: "))

if l1 < l2 + l3 and l2 < l1 + l3 and l3 < l1 + l2:
    print("Os lados formam um triângulo.")

    if l1 == l2 == l3:
        print("É um triangulo equilatero.")
    elif l1 == l2 or l1 == l3 or l2 == l3:
        print("É um triangulo isóceles.")
    else:
        print("é um triangulo escaleno. ")