def q_69():
    prt = int(input("Digite o primeiro termo: "))
    sla = int(input("Digite a razão: "))
    
    sm = 0
    trm = prt
    
    print("Os 10 primeiros termos da PA são:")
    
    for pa in range(10):
        print(trm, end=" ")
        sm += trm
        trm += trm
    
    print("A soma dos termos é:", sm)