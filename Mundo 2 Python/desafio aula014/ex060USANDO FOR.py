print('\033[1;33m='*30)
print('\033[1;30;45m{: ^30}\033[m'.format('DESAFIO 060'))
print('\033[1;33m='*30)

num = int(input('\033[1;36mDigite um número: '))
multiplicador = 1
fatorial = 0
cont = num
if num == 0 :
    print('\033[1;32mO fatorial de 0 é 1')
    print('\033[1;31m0!\033[1;34m=\033[1;32m1')
elif num == 1 :
    print('\033[1;32mO fatorial de 1 é 1')
    print('\033[1;31m1!\033[1;34m=\033[1;32m1')
else:
    print('\033[1;31m{}!\033[34;1m=\033[1;32m'.format(num),end='')

    for c in range(num,1,-1):
        if cont == num :
            fatorial = cont * (cont-1)
            cont = cont - 2
        elif cont != num :
            fatorial = cont * fatorial
            cont = cont - 1
        print(c,end='X')

    print('1\033[34;1m=\033[1;32m{}'.format(fatorial))
    print('O fatorial de {} é {} '.format(num,fatorial))
