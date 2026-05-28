def q_60():
    maiorid = 0
    menorid = 0
    quandp = 0
    idadeg = 0
    mais30 = 0
    menor18 =0
    nme = ''
    iddd = ''
    while True :
        nm = input('digite o nome:')
        idd = int(input('diga sua idade:'))
        sx = input('diga seu sexo(M/F):')
        vld = input('voce quer continuar(S/N)')
        quandp += 1
        idadeg += idd
        if sx == 'M' or sx == 'm':
            if idd >= 30:
                mais30 += 1
        if sx == 'F' or sx == 'f':
            if idd<= 18:
                menor18 += 1
            if menorid == 0 or menorid > idd:
                nme = nm
        if maiorid == 0 or maiorid < idd:
                iddd = nm
        if vld == 'N' or vld == 'n':
            break
    media = idadeg / quandp
    
    print(f'a a pessoa mais velha é {iddd}')
    print(f'a mulher mais joven é {nme}')
    print(f'a media de idade do grupo é {media} anos.')
    print(f'{mais30} tem mais de trinta anos.')
    print(f'{menor18} mulheres tem menos de 18 anos.')
    
