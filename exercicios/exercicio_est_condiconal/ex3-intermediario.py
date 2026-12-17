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
