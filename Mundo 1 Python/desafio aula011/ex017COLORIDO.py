print('\033[1;31m{:=^35}'.format('\033[1;32mDESAFIO 017\033[1;31m'))
import math
ca = float(input('\033[1;32mDigite o tamanho do lado do triangulo: '))
co = float(input('\033[1;32mDigite o tamanho do outro lado: '))
h = float(ca**2+co**2)
print('O terceiro lado é:\033[1;31m ',math.sqrt(h))
print('-'*35)
sa = float(input('\033[1;32mDigite o tamanho do lado do triangulo: '))
so = float(input('Digite o tamanho do outro lado: \033[1;31m'))
sh = float((sa**2+so**2)**(1/2))

print(sh)
print('-'*35)