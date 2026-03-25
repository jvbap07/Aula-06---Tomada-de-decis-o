nota = float(input("Digite a sua média final (0 a 10): "))
presenca = int(input("Digite a pesença em % (0 a 100): "))


if (nota> 10 or nota<0):
    print("Nota Invalida")
elif (presenca>100 or presenca<0):
    print("Presença invalida")
elif (nota>=6 and presenca>=75):
    print("Aprovado")
elif (nota>=4 and presenca>=75):
    print("Exame")
else:
    print("Reprovado")
