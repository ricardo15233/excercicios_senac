def q_42():
    import time
    nmr = int(input('digite um numero para a contagen regreciva:'))
    
    for rge in range(nmr, -1 ,-1):
        print (rge)
        time.sleep(1)
    print ('acabou')