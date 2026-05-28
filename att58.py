def q_58():
    ida = 0
    qdp = 0
    tent = 0
    while True:
        n1 = int(input('digite a nota do aluno:'))
        ida += n1
        qdp += 1
        if tent == 999 :
            break
    mda = ida / qdp
    print(f'tem {qdp} alunos')
    print(f'a media de idade é de {mda} anos')
       
        
