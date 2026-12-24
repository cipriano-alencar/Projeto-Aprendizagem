print('\033[1;31m='*35)
print("\033[1;30;46m{:^35}\033[m".format('DESAFIO 041'))
print('\033[1;31m='*35)
import datetime
ano_atual= int('{}'.format(datetime.date.today().year))
ano_nascimento = int(input('\033[1;34mDigite seu ano de nascimento: '))
idade = int(ano_atual-ano_nascimento)
if idade <= 9 :
    print('\033[1;33mCLASSIFICAÇÃO: \033[1;34mMIRIN')
elif idade > 9 and idade <= 14 :
    print('\033[1;33mCLASSIFICAÇÃO: \033[1;34mINFANTIL')
elif idade > 14 and idade <= 19 :
    print('\033[1;33mCLASSIFICAÇÃO:\033[1;34m JUNIOR')
elif idade > 19 and idade <= 25 :
    print('\033[1;33mCLASSIFICAÇÃO:\033[1;34m SÊNIOR')
else:
    print('\033[1;33mCLASSIFICAÇÃO:\033[1;34m MASTER')

print('\033[1;32mVocê tem\033[1;31m',idade,'\033[1;32mAnos de idade')

