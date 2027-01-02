print('\033[1;31m{:=^35}'.format('\033[1;32mDESAFIO 033\033[1;31m'))

print('\033[1;37mCORREÇÃO do PROF')

a = int(input('\033[1;32mPrimeiro valor: '))
b = int(input('\033[1;32mSegundo valor: '))
c = int(input('\033[1;32mTeceiro valor: '))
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
print('\033[1;32mO menor valor digitado foi\033[1;31m {}'.format(menor))
print('\033[1;32mO valor intermediario foi \033[1;31m{}'.format(medio))
print('\033[1;32mO maior valor digitado foi \033[1;31m{}'.format(maior))
