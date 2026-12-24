print('\033[1;31m='*35)
print('\033[1;30;46m{: ^35}\033[m'.format('DESAFIO 043'))
print('\033[1;31m='*35)

peso = float(input('\033[1;34mQual seu peso em KG\033[1;31m: '))
altura = float(input('\033[1;34mQual sua altura em M\033[1;31m: '))
imc = float('{:.1f}'.format(peso/(altura**2)))

if imc < 18.5 :
    print('\033[1;33mABAIXO DO PESO')
elif imc >= 18.5 and imc < 25 :
    print('\033[1;32mPESO IDEAL')
elif imc >= 25 and imc < 30 :
    print('\033[1;33mSOBREPESO')
elif imc >= 30 and imc < 40 :
    print('\033[1;33mOBESIDADE')
elif imc >= 40 :
    print('\033[1;31mOBESIDADE MORBIDA')

