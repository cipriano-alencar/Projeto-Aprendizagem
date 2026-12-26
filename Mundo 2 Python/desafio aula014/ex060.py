print('\033[1;31m='*30)
print('\033[1;30;45m{: ^30}\033[m'.format('DESAFIO 060'))
print('\033[1;31m='*30)

num = int(input('\033[1;32mDigite um número inteiro qualquer\033[1;31m: '))
numero = int(num)
cont = num - 1

if num == 0:
    print('\033[31;1m0!=1')
elif num == 1:
    print('\033[1;31m1!=1')
else:
    print('\033[34;1m{}!\033[1;31m=\033[32;1m{}X'.format(num, num), end='')
    while num != 0 :
        if cont == 1:
            print(cont,end="\033[31;1m=\033[1;32m")
        else:
            print(cont,end='X')
            cont = cont -1
        if numero == num:
            fatorial = num-1
            fatorial = num * fatorial
            num = num - 1
        else:
            fatorial = fatorial * num

        num=num-1

    print(fatorial)


