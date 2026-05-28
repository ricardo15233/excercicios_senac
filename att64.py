def q_64():
    import time
    
    nmr = int(input("digite um numero para contagen regreciva:"))
    
    for sph in range(nmr, 45, +5):
        print(sph)
        time.sleep(1)
    
    print("acabou")