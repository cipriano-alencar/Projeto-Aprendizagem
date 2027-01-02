print('\033[1;31m{:=^40}'.format('\033[1;32mDESAFIO 035\033[1;31m'))

print('\033[1;31m-¨¨'*10)
print('\033[1;32mANALISADOR DE TRIANGULOS')
print('\033[1;31m¨¨-'*10)
r1 = float(input('\033[1;32mPrimeiro segmento: '))
r2 = float(input('\033[1;32mSegundo segmento: '))
r3 = float(input('\033[1;32mTerceiro segmento: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r2 + r1:
    print('\033[1;32mOs segmentos PODEM FORMAR TRIANGULO')
else:
    print('\033[1;32mOs segmentos \033[1;31mNÃO PODEM FORMAR TRIANGULO')