print('='*35)
dia = float(input('Quantos dias alugados? '))
km = float(input('Quantos Km rodados? '))

t = float((60*dia)+(km*0.15))

print('O total a pagar é de R$:{:.2f}'.format(t))
print('-'*35)