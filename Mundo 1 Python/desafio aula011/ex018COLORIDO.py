
print('\033[1;31m{:=^35}'.format('\033[1;32mDESAFIO 018\033[1;31m'))
import math
a = float(input('\033[1;32mDigite o valor do angulo: '))
ax = math.radians(a)
print('\033[1;32mO seno do angulo \033[1;31m{}\033[1;32m é \033[1;31m{}'.format(a, int((math.sin(ax))*100)/100))
print('\033[1;32mO cosseno do angulo \033[1;31m{} \033[1;32mé \033[1;31m{}'.format(a, int((math.cos(ax))*100)/100))

print('\033[1;32mA tangente do angulo \033[1;31m{}\033[1;32m é \033[1;31m{}'.format(a,int((math.tan(ax))*100)/100))
print('\033[1;31m-'*35)