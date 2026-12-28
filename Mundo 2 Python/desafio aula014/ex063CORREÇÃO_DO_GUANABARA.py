#=================================
#esse eu tive muita dificuldade
#por isso peguei a correção
#=================================
print('Sequencia Fibonacci')
n = int(input('Quantos termos você quer mostra? '))
t1 = 0
t2 = 1
print('{} {}'.format(t1,t2),end='')
cont = 3
while cont <= n :
    t3 = t1 + t2
    t1 = t2
    t2 = t3
    print(' {}'.format(t3),end='')
    cont = cont + 1
print(' FIM')