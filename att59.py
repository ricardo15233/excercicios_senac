def q_59():
    maiorid = 0
    menorid = 0
    quandh = 0
    idadeh = 0
    while True :
        idd = int(input('diga sua idade:'))
        sx = input('diga seu sexo(M/F):')
        vld = input('voce quer continuar(S/N)')
        if sx == 'M' or sx == 'm':
            idadeh += idd
            quandh += 1
        if sx == 'F' or sx == 'f':
            if menorid == 0 or menorid > idd:
                menorid = idd
        if maiorid == 0 or menorid < idd:
            maiorid = idd
        if vld == 'N' or vld == 'n':
            break
        
    media = idadeh / quanth
    
    print(f'a maior idade é {maiorid} anos')
    print(f'foram cadastrados {quandh} homens')
    print(f'a mulher mais joven tem {menorid} anos')
    print(f'a media da idade entre homens é {media}')
    
        
            
            
            
            