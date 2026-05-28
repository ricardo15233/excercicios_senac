def q_33():
    vlr = int(input('qual o valor do imovel(digite apenas numeros)'))
    slr = int(input('digite seu salario:'))
    anos = int(input('digite em quantos anos voce ira pagar:'))
    
    prs = vlr / (anos * 12)
    por = slr * 0.3
    
    if prs <= por :
        print ('o emprestimo foi aprovado')
    else :
        print('o emprestimo nao foi aprovado')
