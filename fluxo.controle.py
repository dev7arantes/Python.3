
# 1 -verificar a temperatura da máquina

# o programa pede a temperatura atual da máquina.
# se a temperatura for 80 graus ou mais, mostra um alerta.
# se for menor que 80 graus, informa que está normal.

# temperatura = int(input("Qual a temperatura atual em graus Celsius?"))

# if temperatura >= 80:
#     print("ALERTA: Alta temperatura!")
# else:
#     print("Temperatura normal")


# 2 - monitorar a temperatura continuamente

# primeiro, pedimos ao usuário a temperatura inicial da máquina.
temperatura = int(input("Digite a temperatura da máquina: "))

# enquanto a temperatura for menor que 80 graus,
# o programa continua monitorando a máquina.
while temperatura < 80:

    # mostra a temperatura atual durante o monitoramento.
    print("Monitorando equipamento", temperatura)

    # aumenta a temperatura em 5 graus a cada repetição.
    temperatura += 5

# quando a temperatura chegar a 80 graus ou mais,
# o monitoramento termina e o programa mostra o alerta.
print("Temperatura elevada!")
