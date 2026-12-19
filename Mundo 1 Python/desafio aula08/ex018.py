
print('{:=^35}'.format('DESAFIO 018'))
import math
a = float(input('Digite o valor do angulo: '))
ax = math.radians(a)
print('O seno do angulo {} é {}'.format(a, int((math.sin(ax))*100)/100))
print('O cosseno do angulo {} é {}'.format(a, int((math.cos(ax))*100)/100))

print('A tangente do angulo {} é {}'.format(a,int((math.tan(ax))*100)/100))
print('-'*35)
