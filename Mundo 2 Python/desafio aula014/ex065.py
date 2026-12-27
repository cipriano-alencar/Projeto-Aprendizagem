print('\033[1;31m='*30)
print('\033[1;37;40m{: ^30}\033[m'.format('DESAFIO 065'))
print('\033[1;31m='*30)
resposta = 'S'
cont = 1
num = int(input('\033[32;1mQuantos números deseja analisar? '))
soma = 0
valor =int()
media = float()
while resposta == "S":
    while num < 0:
        print('\033[1;31mDigite uma quantidade válida!')
        num = int(input('\033[1;32mQuantos números deseja analisar? '))

    if num == 1:

        valor = int(input('\033[1;32mDigite o\033[1;31m {}°\033[1;32m número: '.format(cont)))

        soma = valor + soma
        media = float(soma/cont)
        if cont == 1:
            menor = valor
            maior = valor
        if valor > maior :
            maior = valor
        if valor < menor :
            menor = valor

        cont = cont + 1

        print('\033[1;32mA soma é \033[1;31m{}'.format(soma))
        print('\033[1;32mO maior valor é \033[1;31m{} '.format(maior))
        print('\033[1;32mO menor valor é \033[1;31m{} '.format(menor))
        print('\033[1;32mA média é \033[1;31m{:.2f} '.format(media))

    elif num == 0 :

        if cont == 1:
            menor = valor
            maior = valor
        if valor > maior:
            maior = valor
        if valor < menor:
            menor = valor

        print('\033[1;32mA soma é \033[1;31m{}'.format(soma))
        print('\033[1;32mO maior valor é \033[1;31m{} '.format(maior))
        print('\033[1;32mO menor valor é \033[1;31m{} '.format(menor))
        print('\033[1;32mA média é \033[1;31m{:.2f} '.format(media))


    else :

        while num != 0 :
            num = num - 1
            valor = int(input('Digite o {}° número: '.format(cont)))

            soma = valor + soma
            media = float(soma/cont)
            if cont == 1:
                menor = valor
                maior = valor
            if valor > maior:
                maior = valor
            if valor < menor:
                menor = valor
            cont = cont + 1
        print('\033[1;32mA soma é \033[1;31m{}'.format(soma))
        print('\033[1;32mO maior valor é \033[1;31m{} '.format(maior))
        print('\033[1;32mO menor valor é \033[1;31m{} '.format(menor))
        print('\033[1;32mA média é \033[1;31m{:.2f} '.format(media))


    resposta = str(input('\033[1;34mQuer continuar?\033[1;32m [S/N]')).upper()
    if resposta == 'S':
        num = int(input('\033[1;32mQuantos valores a mais deseja analisar? '))
    else:
        cont = cont - 1
        print('\033[1;37m='*40)
        print('\033[1;32mA soma dos \033[1;31m{}\033[1;32m números foi \033[1;31m{}'.format(cont,soma))
        print('\033[1;32mA media dos \033[1;31m{}\033[1;32m números foi\033[1;31m {:.2f} '.format(cont,media))
        print('\033[1;32mO maior valor entre os \033[1;31m{}\033[1;32m numeros foi o \033[1;31m{}' .format(cont,maior))
        print('\033[1;32mO menor valor entre os \033[1;31m{}\033[1;32m numeros foi o \033[1;31m{}'.format(cont, menor))
        print('\033[1;37m=' * 40)

