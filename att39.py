def q_39():
    import time
    
    nmr = int(input("digite um numero para contagen regreciva:"))
    nmr1 = int(input('digite um numero para acabar:'))
    
    for sph in range(nmr, nmr1, -1):
        print(sph)
        time.sleep(1)
    
    print("acabou")