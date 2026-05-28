def q_25():
    sg1 = float(input('seguimento 1:'))
    sg2 = float(input('seguimento 2:'))
    sg3 = float(input('seguimento 3:'))
    
    posb1 = sg1 +sg2
    posb2 = sg1 +sg3
    posb3 = sg3 +sg2
    
    if sg1 >= posb3 or sg2 >= posb2 or sg3 >= posb1:
        print('Não é possivel formar um triangulo')
    else :
        print('É possivel formar um triangulo')
        
