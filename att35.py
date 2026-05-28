def q_35():
    tipo = input('qual o tipo de carro (popular/luxo)')
    km = int(input('quantos km foram percorridos:'))
    dia = int(input('quantos dias foi usado:'))
    
    prepo = km * 0.2
    prelx = km * 0.3
    
    prepo1 = km * 0.1 
    prelx1 = km * 0.25
    
    if tipo == 'popular' or tipo == 'Popular':
        if km <= 100 :
            sla = (dia * 90)+ (prepo)
        else :
            sla = (dia * 90)+ (prepo1)
        print (sla)
    if tipo == 'luxo' or tipo == 'Luxo':
        if km <= 100 :
            sla = (dia * 150)+ (prelx)
        else :
            sla = (dia * 150)+ (prelx1)
        print (sla)