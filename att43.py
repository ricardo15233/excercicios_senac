def q_43():
    import time
    nmr = int(input('digite um numero para a contagen regreciva:'))
    
    for sla in range(nmr, 0, -1):
        if sla % 4 == 0:
            print (f"[{sla}]")
        else :
            print (sla)
        time.sleep(1)
    
    print ('acabou')