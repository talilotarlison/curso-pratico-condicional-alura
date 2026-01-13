nota1 = float(input("nota 1"))
nota2 = float(input("nota 2"))
nota3 = float(input("nota 3"))

media = (nota1+nota2+nota3)/3
if media >= 7: 
    print('Aprovado')
elif 5 <= media < 7:  
    print('Recuperação')
elif media < 5:  
    print('Reprovado')