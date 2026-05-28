def q_57():
    sm = 0
    sf = 0
    
    while True:
        sx = input('qual o sexo (M/F):')
        slr = float(input('qual o salario:'))
        if sx == 'M' or sx == 'm':
            sm += slr
        if sx == 'F' or sx == 'f':
            sf += slr
        ct = input('voce quer continuar(S/N):')
        if ct == 'N' or ct =='n':
            break
    print(f'total de salários pagos aos homens é de R${sm}')
    print(f'total de salários pagos as mulheres é de R${sf}')
        
    
    
        
        