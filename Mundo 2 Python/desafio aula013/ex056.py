print('\033[1;34m-='*15)
print('\033[1;30;46m{: ^30}\033[m'.format('DESAFIO 056'))
print('\033[1;34m-='*15)

idademaior = None
nomemaior = None
mulhermenor = 0
soma = 0
for c in range(1,5):
    nome = str(input('\033[1;32mNome da \033[1;31m{}°\033[1;32m pessoa: '.format(c))).title()
    idade = int(input('Idade da \033[1;31m{}°\033[1;32m pessoa: '.format(c)))
    soma = int(idade + soma)
    media = (soma/4)

    print('''\033[34;1mSEXO DIGITE\033[1;31m
    [ 1 ] MASCULINO
    [ 2 ] FEMININO''')
    sexo = int(input('\033[1;32mQual seu sexo? '))
    if sexo == 1 :
        sexo = "MASCULINO"
    elif sexo == 2 :
        sexo = 'FEMININO'
    else:
        print('\033[1;31mOPÇÃO INVALIDA')
    if idademaior == None :
        idademaior = idade
    if idade >= idademaior and sexo == "MASCULINO" :
        nomemaior = nome
        idademaior = idade
    if idade < 20 and sexo == 'FEMININO' :
        mulhermenor = (mulhermenor+1)

print('''\033[1;32mA MÉDIA das idades é \033[1;31m{:.2f}
\033[1;32mO homem mais velho é o \033[1;31m{}
{} \033[1;32mmulheres tem menos de 20 anos'''.format(media,nomemaior,mulhermenor))





