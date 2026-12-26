print('\033[1;35m='*30)
print('\033[1;30;43m{: ^30}\033[m'.format('DESAFIO 057'))
print('\033[1;35m='*30)
sexo = "A"
while sexo not in ('M','F'):
    sexo = str(input("\033[1;34mQual seu sexo? [M/F]")).upper().strip()
    if sexo !='M' and sexo != 'F':
        print('\033[1;31mOPÇÃO INVALIDA')
        print('\033[1;32mTENTE NOVAMENTE')
    else:
        print('\033[1;32mSexo REGISTRADO')

