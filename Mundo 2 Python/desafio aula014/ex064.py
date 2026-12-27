print('\033[1;30m='*30)
print('\033[1;37;40m{: ^30}\033[m'.format('DESAFIO 064'))
print('\033[1;30m='*30)

cont = 1
soma = 0
termo = 1
print('\033[31;1mOBS: Para parar digite 999')
while cont != 999 :
    cont = int(input('\033[1;32mDigite o {}° número: '.format(termo)))

    if cont != 999 :
        soma = soma + cont
        termo = termo + 1
    else :
        termo = termo - 1
        print('Fim')


print('\033[1;36mAo todo foram digitados \033[31;1m{} \033[36mnúmero'.format(termo))
print('A soma deles é igual: \033[31;1m{}'.format((soma)))

