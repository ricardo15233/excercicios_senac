def q_79():
    nmr = []
    
    for valor in range(10):
        numeros = int(input('Digite um numero: '))
        numeros.append(nmr)
        
    print('Numeros pares digitados: ')
    
    for posicao in range (10):
        if (numeros[posicao]) % 2 == 0:
            print("numero:", nmr[posicao], "Posição:", posicao)