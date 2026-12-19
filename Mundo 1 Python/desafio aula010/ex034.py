print('{:=^35}'.format('DESAFIO 034'))
s = float(input('Qual valor do seu salario RS: '))
if s > 1250.00:
    print('Seu novo salário sera de R$:{:.2f}'.format((s*110)/100))
else:
    print('Seu novo salário sera de R$:{:.2f}'.format((s*115)/100))
print('-'*35)