from random import random

print('\033[1;31m{:=^35}'.format("\033[1;32mDESAFIO 16\033[1;31m"))
n = float(input('\033[1;34mDigite um numero: '))
print('\033[1;32mO número \033[1;31m{} \033[1;32mtem a parte inteira \033[1;31m{}'.format(n,int(n)))
print('-'*35)
print(' ')
import random
import math

num = random.uniform(1, 10000)

print('\033[1;32mO numero aleatorio \033[1;31m{}\033[1;32m \ntem a parte inteira \033[1;31m{} '.format(num,int(num)))
print('\033[1;32mA redondado para cima fica \033[1;31m{}'.format(math.ceil(num)))
print('-'*35)
