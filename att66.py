def q_66():
    import time
    
    nmr = int(input("digite um numero para contagen regreciva:"))
    
    for sph in range(10):
        print(f'{nmr} x {sph + 1} = {nmr * (sph + 1)}')
        
        
        time.sleep(1)
        
    
    print("acabou")
