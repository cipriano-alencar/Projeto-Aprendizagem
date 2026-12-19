print('{:=^40}'.format('DESAFIO 035'))
'''r1 =float(input('Digite o comprimento da 1°reta: '))
r2 =float(input('Digite o comprimento da 2°reta: '))
r3 =float(input('Digite o comprimento da 3°reta: '))
if r3 > r2 and r3 > r1 and (r1+r2) > r3 or r1 > r2 and r1 > r3 and (r2+r3) > r1 or r2 > r1 and r2 > r3 and (r1+r3) > r2:
    print('SIM isso pode formar um triangulo')

else:
    print('NÃO, isso nao pode ser um triangulo')'''
print('-¨¨'*10)
print('ANALISADOR DE TRIANGULOS')
print('¨¨-'*10)
r1 = float(input('Primeiro segmento: '))
r2 = float(input('Segundo segmento: '))
r3 = float(input('Terceiro segmento: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r2 + r1:
    print('Os segmentos PODEM FORMAR TRIANGULO')
else:
    print('Os segmentos NÃO PODEM FORMAR TRIANGULO')