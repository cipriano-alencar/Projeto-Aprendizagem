#=============================================
#Esse exercicio eu consegui fazer, porém ...
#A resolução do guanabara foi bem diferente
#=============================================

somaidade = 0
media = 0
maiorH = 0
nomeV = ''
totMulher20 = 0
for p in range(1,5):
    print('------{}°PESSOA------'.format(p))
    nome = str(input('Nome: ')).strip()
    idade = int(input('Idadee: '))
    sexo = str(input('Sexo [M/F]: ')).strip().upper()
    somaidade = somaidade+idade
    if p == 1 and sexo =="M":
        maiorH = idade
        nomeV = nome
    if sexo == 'M' and idade > maiorH:
        maiorH = idade
        nomeV = nome
    if sexo == 'F' and idade < 20:
        totMulher20 = totMulher20 + 1
media = somaidade/4
print('A média do grupo é {:.2f}'.format(media))
print('O homem mais velho é o {} e ele tem {} anos'.format(nomeV,maiorH))
print('Ao todo são {} mulheres com menos de 20 anos'.format(totMulher20))
