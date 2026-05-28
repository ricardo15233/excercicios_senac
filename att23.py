def q_23():
    nome = input('Digite seu nome:')
    sx = input('Digite seu sexo digite (M/F):')
    sx = sx.lower()
    valor = int(input('Digite o valor da compra(digite apenas numeros):'))
    desh = valor - valor * 0.05
    desm = valor - valor * 0.13
    if sx == 'm':
        print (f'seu valor a pagar com desconto é R${desh}')
    if sx == 'f':
        print (f'seu valor a pagar com desconto é R${desm}')