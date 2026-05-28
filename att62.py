def q_62():
    quant = 0
    idda = 0
    ps20 = 0
    
    while True:
        nome = input('qual o nome:')
        idd = int(input('qual sua idade:'))
        vld = input('voce quer continuar:')
        quant += 1
        idda += idd
        
        if idd >= 21 :
            ps20 += 1
    media = idda /quant
    
    print(f'foram digitadas {quant} idades.')
    print(f'a media é {media} anos.')
    print(f'{ps20} tem mais de vinte anos.')