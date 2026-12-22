print()
print()
print()
import datetime
ano_atual= int('{}'.format(datetime.date.today().year))
ano_nascimento = int(input('Digite seu ano de nascimento: '))
idade = int(ano_atual-ano_nascimento)
if idade <= 9 :
    print('CLASSIFICAÇÃO: MIRIN')
elif idade > 9 and idade <= 14 :
    print('CLASSIFICAÇÃO: INFANTIL')
elif idade > 14 and idade <= 19 :
    print('CLASSIFICAÇÃO: JUNIOR')
elif idade > 19 and idade <= 20 :
    print('CLASSIFICAÇÃO: SÊNIOR')
else:
    print('CLASSIFICAÇÃO: MASTER')

print('Você tem',idade,'Anos de idade')