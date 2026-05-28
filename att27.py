def q_27():
    nota1 = float(input('nota 1:'))
    nota2 = float(input('nota 2:'))
    media = (nota1 + nota2) / 2
    
    if media > 5 and media < 6.9:
        print('esta de recuperacao')
    if media < 4.9 :
        print('esta reprovado')
    if media >= 7:
        print('esta aprovado')
    
    
    
