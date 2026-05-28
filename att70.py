def q_70():
    n1 = 1
    n2 = 1
    
    print('Os 10 primeiros termos da sequência de Fibonacci são:')
    
    for fibo in range(10):
        print(n1, end=' ')
        n3 = n1 + n2
        n1 = n2
        n2 = n3