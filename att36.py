def q_36():
    horas = float(input('quantas horas de atividade este mes:'))
    
    if horas <= 10:
        gnh = (horas * 2) * 0.05
    if horas > 10 and horas <= 20:
        gnh = (horas * 5) * 0.05
    if horas > 20:
        gnh = (horas * 10)* 0.05
        
    print (f'seus ganhos este meis foi de R${gnh}')