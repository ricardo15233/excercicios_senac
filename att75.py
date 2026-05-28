def q_75():
    vetor = []
    
    n1 = 1
    n2 = 1
    
    for sla in range(16):
        vetor.append(n1)
    
        n3 = n1 + n2
        n1 = n2
        n2 = n3
    
    print('')
    for nmr in vetor:
        print(nmr, end=' ')
    
    print('')
    for sla in range(len(vetor)):
        print(sla, end=' ')