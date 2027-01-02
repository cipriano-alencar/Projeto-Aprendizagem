

import random
print('\033[1;31m{:=^35}'.format('\033[1;32mDESAFIO 020\033[1;31m'))
n1 = input('\033[1;32mAluno \033[1;31m1\033[1;32m:')
n2 = input('\033[1;32mAluno \033[1;31m2\033[1;32m:')
n3 = input('\033[1;32mAluno\033[1;31m 3\033[1;32m:')
n4 = input('\033[1;32mAluno \033[1;31m4\033[1;32m:')
lista = [n1 , n2, n3, n4]
random.shuffle(lista)
print('\033[1;32mordem sera:\033[1;31m',(lista))
print('\033[1;31m='*40)

print("\033[1;37m{:^50}".format('NESSE EXERCICIO: PRECISEI DE MUITA AJUDA'))