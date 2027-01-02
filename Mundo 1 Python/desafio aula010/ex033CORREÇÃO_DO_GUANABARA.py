print('CORREÇÃO do PROF')

a = int(input('Primeiro valor: '))
b = int(input('Segundo valor: '))
c = int(input('Teceiro valor: '))
#verificando o menor valor
menor = a
if b < a and b < c:
    menor = b
if c < a and c < b:
    menor = c
#verificando o maior valor
maior = a
if b  > a and b > c:
    maior = b
if c > a and c > b:
    maior = c
medio = a
if b > a and b < c or b > c and b < a:
    medio = b
if c > a and c < b or c > b and c < a:
    medio = c
print('O menor valor digitado foi {}'.format(menor))
print('O valor intermediario foi {}'.format(medio))
print('O maior valor digitado foi {}'.format(maior))
