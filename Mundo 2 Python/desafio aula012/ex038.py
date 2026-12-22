print('\033[1;31m='*35)
print('\033[1;30;44m{: ^35}\033[m'.format('DESAFIO 038'))
print('\033[1;31m='*35)
primeiro = int(input('Digite um numero: '))
segundo = int(input('Digite outro numero: '))
if primeiro == segundo :
    print('\033[1;32mOS DOIS VALORES SÃO IGUAIS')
elif primeiro > segundo :
    print('\033[1;32mO PRIMEIRO VALOR: {} É MAIOR '.format(primeiro))
else:
    print('\033[1;32mO SEGUNDO VALOR: {} É MAIOR'.format(segundo))
