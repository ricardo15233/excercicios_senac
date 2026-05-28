def q_37():
    gnr = input('Qual e o seu genero (M/F):')
    slr = float(input('Qual o seu salario:'))
    anos = float(input('Quantos anos na empresa:'))
    
    if gnr == 'F' or gnr == 'f':
        if anos < 15:
            amtf = slr + slr* 0.05
        if anos >= 15 and anos <= 20:
            amtf = slr + slr* 0.12
        if anos >20:
            amtf = slr + slr* 0.23
        print(f'seu salario com aumento e de R${amtf}')
    if gnr == 'M' or gnr == 'm':
        if anos < 15:
            amtm = slr + slr* 0.03
        if anos >= 15 and anos <= 20:
            amtm = slr + slr* 0.13
        if anos >20:
            amtm = slr + slr* 0.25
        print(f'seu salario com aumento e de R${amtm}')
    
    
    
        
        
    
    
