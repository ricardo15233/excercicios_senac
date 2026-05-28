def q_19():
    nome = input('digite o nome do aluno:')
    n1 = float(input('digite a primeira nota:'))
    n2 = float(input('digite a segunda nota:'))
    
    mda = (n1 + n2)
    mda1 = mda / 2
    
    if mda1>7.0 :
        print(f'o aluno {nome} ficou acima da media')
    if mda1<7.0 :
        print(f'o aluno {nome} ficou abaixo da media')
    if mda1 == 7 :
        print(f'o aluno {nome} ficou na media')
