from time import sleep

print('\033[1;31m='*30)
print('\033[1;30;45m{: ^30}\033[m'.format('DESAFIO 059'))
print('\033[1;31m='*30)

num1 = int(input('\033[1;34mDigite o 1° numero\033[1;31m: '))
num2 = int(input('\033[1;34mDigite o 2° numero\033[1;31m: '))
soma = num1 + num2
novo = 0
multiplicador = num2 * num1

num = 0
cont = 2
if num1 >= num2 :
    maior = num1
else:
    maior = num2
while num != 5:
    print('\033[1;32mDigite o numero para: ')
    print('''\033[1;36m[ 1 ] SOMAR
[ 2 ] MULTIPLICAR
[ 3 ] MAIOR
[ 4 ] NOVOS NÚMEROS
[ 5 ] SAIR DO PROGRAMA''')
    print('')
    num = int(input('\033[1;32mQual opção? '))
    if num == 1:
        print('\033[31;1m-='*10)
        print('')
        print('\033[1;32mA soma dos valore é \033[1;31m{}'.format(soma))
        print('')
        print('\033[31;1m-=' * 10)
    elif num == 2 :
        print('\033[31;1m-=' * 10)
        print('')
        print('\033[1;32mO produto dos valores é igual a \033[1;31m{}'.format(multiplicador))
        print('')
        print('\033[31;1m-=' * 10)
    elif num == 4 :
        cont = cont + 1
        print('\033[31;1m-=' * 10)
        print('')
        novo = int(input('\033[1;32mDigite o \033[1;31m{}°\033[1;32m numero: '.format(cont)))
        print('')
        print('\033[31;1m-=' * 10)
        soma = soma + novo
        multiplicador = multiplicador * novo
        if novo >= maior:
            maior = novo

    elif num == 3 :
        print('\033[31;1m-=' * 10)
        print('')

        print('\033[1;32mO Maior valor digitado até o momento foi \033[1;31m{}'.format(maior))
        print('')
        print('\033[31;1m-=' * 10)



    elif num == 5 :
        print('\033[1;33mFinalizando')
        print('.')
        sleep(1)
        print('.')
        sleep(1)
        print('.')
        sleep(1)
    else:
        print('\033[31;1m-=' * 10)
        print('')
        print('\033[1;31mOPÇÃO INVALIDA')
        print('')
        print('\033[31;1m-=' * 10)

    sleep(3)