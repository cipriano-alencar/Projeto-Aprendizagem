print('{:=^35}'.format('DESAFIO 017'))
import math
ca = float(input('Digite o tamanho do lado do triangulo: '))
co = float(input('Digite o tamanho do outro lado: '))
h = float(ca**2+co**2)
print('O terceiro lado é: ',math.sqrt(h))
print('-'*35)
sa = float(input('Digite o tamanho do lado do triangulo: '))
so = float(input('Digite o tamanho do outro lado: '))
sh = float((sa**2+so**2)**(1/2))

print(sh)
print('-'*35)