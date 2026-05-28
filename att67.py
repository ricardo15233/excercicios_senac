def q_67():
    import time
    
    nmr = int(input("digite um numero para contagen regreciva:"))
    
    for sph in range(0, nmr, +1):
        print(sph, ',', end = " " )
        time.sleep(1)
    
    print("FIM")
