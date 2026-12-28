#=================================
#Eu tive dificuldade para fazer,
#por esse motivo peguei a correção
#=================================
n = int(input('Digite um numero para calcular o fatorial: '))
c = n
f = 1
print('Calculando\n{}! = '.format(n),end='')
while c > 0:
    print('{}'.format(c),end="")
    print(' X ' if c > 1 else ' = ',end="")
    f = f * c
    c = c - 1
print('{}'.format(f))
print('\nO fatorial de {} é {} '.format(n,f))