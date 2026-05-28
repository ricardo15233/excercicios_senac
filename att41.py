def q_41():
    import time
    
    nmr = int(input("digite um numero para contagen regreciva de cinco em cinco:"))
    
    for sph in range(nmr,-5, -5):
        print(sph)
        time.sleep(1)
    
    print("acabou")