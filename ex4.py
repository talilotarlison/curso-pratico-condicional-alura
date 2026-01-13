temperatura_permitida = 25

temperatura_atual = float(input("temperatura atual"))

if (temperatura_atual > temperatura_permitida ):
    print("alerta temperatura alta")
else:
    print('temperatura normal')