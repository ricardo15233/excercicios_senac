def q_24():
    dis = float(input('digite a distancia(digite apenas numeros):'))
    trf1 = dis * 0.50
    trf2 = dis * 0.45
    
    if dis < 200 :
        print (f'O valor a pagar é:R${trf1}')
    if dis >= 200 :
        print (f'O valor a pagar é:R${trf2}')
