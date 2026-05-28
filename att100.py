def q_100():
    def Media(nota1, nota2):
        return (nota1 + nota2) / 2
    
    def Situacao(media):
        if media >= 7:
            return 'APROVADO'
        elif media >= 5:
            return 'RECUPERAÇÃO'
        else:
            return 'REPROVADO'
    
    n1 = float(input('Primeira nota: '))
    n2 = float(input('Segunda nota: '))
    
    media_aluno = Media(n1, n2)
    print(f'Média: {media_aluno:.2f}')
    print(f'Situação: {Situacao(media_aluno)}')