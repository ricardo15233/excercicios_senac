def q_18():
    anon = int(input('qual o seu ano de nascimento:'))
    anoa = int(input('em que ano estamos:'))
    
    idade = anoa - anon
    if idade>16 :
        print('voce ja pode votar')
    if idade<16 :
        print('voce ainda nao pode votar')