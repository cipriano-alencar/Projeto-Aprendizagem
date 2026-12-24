print('\033[1;33m-='*15)
print('\033[1;30;45m{: ^30}\033[m'.format('DESAFIO 055'))
print('\033[1;33m-='*15)
maior_peso = None
menor_peso = None
for c in range(1,6):
    peso = float(input('\033[1;35mPeso em KG da \033[1;31m{}°\033[1;35m pessoa KG: '.format(c)))
    if maior_peso == None :
        maior_peso = peso
        menor_peso = peso
    else:
        if peso >= maior_peso :
            maior_peso =float(peso)
        if peso <= menor_peso :
            (menor_peso) = float(peso)

print('''\033[1;32mO MAIOR peso foi \033[1;31m{}
\033[1;34mO MENOR peso foi \033[1;31m{}'''.format(maior_peso,menor_peso))