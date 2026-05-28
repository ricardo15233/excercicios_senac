def q_16():
    tpfum = int(input('Quantos cigaros voce fuma por dia (digite apenas numeros):'))
    tdf = int(input('A quantos anos voce fuma (digite apenas numeros):'))
    tdf1 = tdf * 365
    dtv = tpfum * tdf1 *10
    dtv1 = dtv / 144
    print (f'voce perdera {dtv1:.5} dias de vida')