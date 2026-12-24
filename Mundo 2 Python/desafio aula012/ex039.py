print('\033[1;31m-\033[m'*35)
print('\033[1;46;30m{: ^35}\033[m'.format('DESAFIO 039'))
print('\033[1;31m-'*35)
print('\033[1;34mInforme seu ano de nascimento ABAIXO')
ano = int(input('\033[1;34mAno de nascimento com 4 digitos\033[1;31m: '))
import datetime
ano_atual = int('{}'.format(datetime.date.today().year))
idade = abs(ano-ano_atual)
if idade == 18 :
    print('\033[1;32mESTÁ DENTRO DO PRAZO')
    print('\033[1;34mVocê precisa se alistar esse ano')
elif idade > 18 :
    print('\033[1;31mJÁ PASSOU DO PRAZO')
    print('\033[1;34mJá passou \033[1;31m{} anos\033[1;34m do  seu prazo de alistamento'.format(idade-18))
else:
    print('\033[1;32mAINDA ESTA NO PRAZO')
    print("Ainda falta \033[1;34m{} anos\033[1;32m para você se alistar".format(18-idade))
