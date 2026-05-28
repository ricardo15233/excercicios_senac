def q_44():
    import time
    
    pv = int(input('Digite o primeiro Valor:'))
    sv = int(input('Digite o último Valor:'))
    ic = int(input('Digite o incremento:'))
    
    for sph in range(pv,sv, -1*ic):
        print(sph)
        time.sleep(1)
    
    print("acabou")