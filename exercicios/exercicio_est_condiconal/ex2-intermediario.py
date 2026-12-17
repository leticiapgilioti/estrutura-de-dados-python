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