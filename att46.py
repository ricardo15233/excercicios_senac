def q_46():
    import time
    
    pv = int(input('Digite o primeiro Valor:'))
    sv = int(input('Digite o último Valor:'))
    ic = int(input('Digite o incremento:'))
    soma = 0
    if pv < sv:
        for sph in range(pv,sv+1, +1*ic):
            print(sph)
            soma += sph
            time.sleep(1)   
    if pv > sv:
        for sph in range(sv,pv+1, +1*ic):
            print(sph)
            soma =soma + sph
            time.sleep(1)
    
    print("acabou")
    print('soma total',soma)