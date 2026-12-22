print(' ')
print(' ')
print(' ')
print('Informe seu ano de nascimento:')
ano = int(input('Ano denascimento com 4 digitos: '))
import datetime
ano_atual = int('{}'.format(datetime.date.today().year))
idade = abs(ano-ano_atual)
if idade == 18 :
    print('ESTÁ DENTRO DO PRAZO')
    print('Você precisa se alistar esse ano')
elif idade > 18 :
    print('JÁ PASSOU DO PRAZO')
    print('Já passou {} anos do  seu prazo de alistamento'.format(idade-18))
else:
    print('AINDA ESTA NO PRAZO')
    print("Ainda falta {} anos para você se alistar".format(18-idade))
