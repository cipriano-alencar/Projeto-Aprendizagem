print('\033[1;31m='*35)
dia = float(input('\033[1;32mQuantos dias alugados? '))
km = float(input('\033[1;32mQuantos Km rodados? '))

t = float((60*dia)+(km*0.15))

print('\033[1;32mO total a pagar é de \033[1;31mR$:{:.2f}'.format(t))
print('-'*35)