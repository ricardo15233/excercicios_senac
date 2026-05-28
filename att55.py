def q_55():
    import random
    
    ns =  random.randint(1,10)
    ten1 = int(input('digite um numero:'))
    if ten1 == ns :
        print ('voce acertou')
    else :
        print ('voce errou')
        ten2 = int(input('digite um numero:'))
        if ten2 == ns :
            print ('voce acertou')
        else :
            print ('voce errou')
            ten3 = int(input('digite um numero:'))
            if ten3 == ns :
                print ('voce acertou')
            else :
                print ('voce errou')
                ten4 = int(input('digite um numero:'))
                if ten4 == ns :
                    print ('voce acertou')
                else :
                    print ('voce errou')
                    print('game over')
