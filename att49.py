def q_49():
    vld = 0
    vldp = 0
    tent = 0
    while True:
        n1 = int(input('digite um numero:'))
        if n1 %2 == 0:
            vld += 1 
        else:
            vldp += 1
        tent += 1
        if tent == 6 :
            break
    print(f'tem {vld} numeros pares.')
    print(f'tem {vldp} numeros impares.')   
        