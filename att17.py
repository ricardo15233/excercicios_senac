def q_17():
    vlc = float(input('digite a velocidade:'))
    mlt = vlc - 80
    mlt1 = mlt * 5
    if mlt > 0 :
        print (f'voce foi multado em {mlt1} reais')
    else:
        print ('voce nao foi multado')