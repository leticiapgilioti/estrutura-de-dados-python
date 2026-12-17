x = float(input("Digite o número da coordenada x: "))
y = float(input("Digite o numero da coordenada y: "))

if x > 0 and y > 0:
    print("Está no quadrante 1.")
elif x < 0 and y > 0:
    print("Está no quadrante 2.")
elif x < 0 and y < 0:
    print("Está no quadrante 3.")
elif x > 0 and y < 0:
    print("Está no quadrante 4.")
elif x==0 or y==0:
    print("Eixo")

