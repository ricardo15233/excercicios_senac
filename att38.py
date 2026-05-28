def q_38():
    import time
    
    nmr = int(input("digite um numero para contagen regreciva:"))
    
    for sph in range(nmr, -1, -1):
        print(sph)
        time.sleep(1)
    
    print("acabou")