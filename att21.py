def q_21():
    ano = int(input('digite o ano:'))
    
    if ano %4 == 0:
        print('esse ano é bissexto')
    if ano %4 != 0:
        print('esse ano não é bissexto')
