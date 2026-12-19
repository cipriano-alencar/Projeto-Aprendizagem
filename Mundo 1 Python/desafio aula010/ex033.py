print('{:=^35}'.format('DESAFIO 033'))
"""n1 = int(input('digite um numero: '))
n2 = int(input('digite outro numero: '))
n3 = int(input('digite outro numero: '))

if n1 > n2 and n1 > n3:
    h1 = int(n1)
if n2 > n1 and n2 > n3:
    h1 = int(n2)
if n3 > n1 and n3 > n2:
    h1 =int(n3)
if n2 > n1 and n2 < n3:
    h2 =int(n2)
if n2 < n1 and n2 > n3:
    h2 =int(n2)
if n3 > n1 and n3 < n2:
    h2 = int(n3)
if n3 < n1 and n3 > n2:
    h2 = int(n3)
if n1 < n2 and n1 < n3:
    h3 = int(n1)
if n2 < n1 and n2 < n3:
    h3 = int(n2)
if n3 < n1 and n3 < n2:
    h3 = int(n3)
print('O numero maior é {}\nO numero intermediario é {}\nO menor numero é {}'.format(h1, h2, h3))
print('='*60)"""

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

