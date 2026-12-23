print('\033[1;31m='*35)
print('\033[1;30;46m{: ^35}\033[m'.format('ANALISADOR DE TRIANGULOS'))
print('\033[1;31m='*35)
r1 = float(input('\033[1;34mPrimeiro segmento\033[1;31m: '))
r2 = float(input('\033[1;34mSegundo segmento\033[1;31m: '))
r3 = float(input('\033[1;34mTerceiro segmento\033[1;31m: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r2 + r1:
    print('\033[1;32mOs segmentos PODEM FORMAR TRIANGULO')
    if r1 != r2 and r1 != r3 and r2 != r3  :
        print('\033[1;34mO TRIANGULO FORMADO É O \033[1;33mESCALENO')
    elif r1 == r2 and r1 == r3 and r2 == r3 :
        print('\033[1;34mO TRIANGULO FORMADO É \033[1;33mEQUILÁTERO')
    elif r1 == r2 and r1 != r3 or r1 == r3 and r1 != r2 or r2 == r3 and r2 != r1 :
        print('\033[1;34mO TRIANGULO FORMADO É \033[1;33mISÓSCELES')
else:
    print('\033[1;31mOs segmentos NÃO PODEM FORMAR TRIANGULO')