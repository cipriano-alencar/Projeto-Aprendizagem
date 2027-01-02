#peguei essa correção pq a resoluçao do guanabara
#ficou diferente do meu exercício

while True:
    n = int(input('Quer ver a tabuada de qual valor?'))
    print('-' * 30)
    if n < 0:
        print('Tabuada encerrada.Volte sempre!')
        break


    for c in range(1,11):
        print(f'{n} X {c} = {n*c}')
    print('-'*30)