def q_40():
    import time
    
    nmr = int(input("digite um numero para contagen progreciva de tres em tres:"))
    
    for sph in range(0, nmr+3, +3):
        print(sph)
        time.sleep(1)
    
    print("acabou")