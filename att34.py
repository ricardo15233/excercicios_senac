def q_34():
    ps = float(input('qual o seu peso:'))
    atr = float(input('qual a sua altura:'))
    
    imc = ps / atr ** 2
    if imc <= 18.5:
        print ('abaixo do peso')
    if imc > 18.5 and imc <= 25:
        print ('peso ideal')
    if imc > 25 and imc <= 30:
        print ('sobrepeso')
    if imc > 30 and imc <= 40:
        print ('obesidade')
    if imc > 40 :
        print ('obesidade morbida')