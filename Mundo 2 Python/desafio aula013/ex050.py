print('\033[1;33m-='*15)
print('\033[1;30;46m{: ^30}\033[m'.format('DESAFIO 050'))
print('\033[1;33m-='*15)
s = int(0)
for c in range(1,7):

    num = int(input('\033[1;34mDigite o \033[1;31m{}° \033[1;34mnúmero\033[1;31m: '.format(c)))

    if num%2 == 0 :
        s = int (s + num)
print('\033[1;32mA soma dos números pares é \033[1;31m{}'.format(s))