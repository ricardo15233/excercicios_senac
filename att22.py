def q_22():
    anon = int (input('que ano voce nasceu:'))
    idade = 2026 - anon
    v1 = idade - 18
    
    if v1 == 0 :
        print ('voce esta no ano de alistamento')
    if v1 > 0 :
        print (f'voce deveria ter se alistado a {v1} anos')
    if v1 < 0 :
        v1 = v1 *-1
        print (f'faltan {v1} anos para se alistar')
    
    
        