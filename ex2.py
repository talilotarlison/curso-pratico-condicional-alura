num_dias = []

# Initialize a variable before the loop
count = 1 

# The loop continues as long as the condition (count < 5) is True
while count <= 3:
    dias = int(input('numero de dias?'))
    if (dias > 0):
        num_dias.append(dias)
        
        count = count + 1

    else:
        print("numero negativo nao pode ser adicionado")


soma_dias = sum(num_dias) 
print(f'numero total de dias e {soma_dias}')