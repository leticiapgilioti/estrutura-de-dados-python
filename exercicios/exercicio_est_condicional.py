#exercicio 1 basico
numero = int(input("Digite um número inteiro:"))

if numero % 2 ==0: #% é usado para saber o resto da divisão.
    print("O número é par")
else:
    print("O número é ímpar")

#exercicio 2 basico
idade = int(input("Digite sua idade:"))

if idade >=18:
    print("Você é maior de idade")
else:
    print("Você é menor de idade")

#exercicio 3 basico
valor_compra = float(input("Digite o valor total da compra: "))

if valor_compra > 100:
    desconto = valor_compra * 0.1
    valor_final = valor_compra - desconto
    print (valor_final)

else:
    desconto = valor_compra *0.05
    valor_final = valor_compra - desconto
    print(valor_final)

#exercicio 4 basico
numero = int(input("Digite um numero de 0 a 6:"))

if numero == 0:
    print("É domingo.")
elif numero == 1:
    print("É segunda-feira.")
elif numero == 2:
    print("É terça-feira.")
elif numero == 3:
    print("É quarta-feira.")        
elif numero == 4:
    print("É quinta-feira.")
elif numero == 5:
    print("É sexta-feira.") 
elif numero == 6:
    print("É sábado.")

else:
    print("Número inválido.")   

#exercicio 5 basico
ano = int(input("Digite um ano: "))

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0): 
    #se o resultado da divisão do ano / 4 for = 0 E o resultado da divisão por 100 tbm, for diferente ou igual a 0. Ou o resultado da divisão de 400 = 0, é bissexto.
    print("Este é um ano bissexto. ")
else:
    print("Este não é um ano bissexto. ")

#exercicio 1 intermediario
n1 = (float(input("Digite um número: ")))
n2 = (float(input("Digite outro número: ")))
n3 = (float(input("Digite outro número: ")))

if n1 >= n2 and n1 >= n3:
    print ("O maior é: ", n1)
elif n2 >= n1 and n2 >= n3:
    print("O maior é: ", n2)
else:
    print("O maior é: ", n3)

#exercicio 2 intermediario
peso = float(input("Digite seu peso em quilos: "))
altura = float (input("Digite sua altura em metros: "))
imc = peso / (altura ** 2)

if imc < 18.5:
    print("Você está abaixo peso! ")
elif 18.5 <= imc < 25:
    print("Você está no peso ideal/normal! ")
elif 25 <= imc < 30:
    print("Você está sobrepeso!")
else:
    print("Você está obeso.")

#exercicio 3 intermediario
nota = (float(input("Digite a sua nota de 0 a 10: ")))
 
if nota >= 9 and nota <10:
    print("Você tirou nota A. Parabéns! ")
elif nota <9 and nota == 7:
    print("Você tirou nota B.")
elif nota <7 and nota ==5:
    print("Você tirou nota C.")
elif nota <5 and nota ==3:
    print("Você tioru nota D.")
elif nota <3:
    print("Você tirou nota E.")
else:
    print("Nota inválida.")

#exercicio 4 intermediario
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

#exercicio 5 intermediario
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

