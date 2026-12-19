print('{:=^60}'.format('DESAFIO 023'))
n = (input('Digite um numero:')).zfill(4)

print('-'*60)
print('SEU NUMERO TEM:')
print('UNIDADES: {}'.format(n[-1]))
print('DEZENAS: {}'.format(n[-2]))
print('CENTENAS:{}'.format(n[-3]))
print('MILHAR: {}'.format(n[-4]))