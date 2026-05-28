def q_63():
    sm = 0
    mnrv = 0 
    quant = 0
    pares = 0
    
    while True:
        nmr  = int(input('digite um numero:'))
        vdr = input('voce quer continuar:')
        quant += 1
        sm += nmr
        if mnrv == 0 or mnrv < nmr:
            mnrv = nmr
        if nmr %2 == 0 :
            pares +=1
    media = sm / quant
    
    print(f'o somatorio entre eles é {sm}')
    print(f'o menor numero é {mnrv}')
    print(f'a media entre eles é {media}')
    print(f'{pares} valores sao pares')