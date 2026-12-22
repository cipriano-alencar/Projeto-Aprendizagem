print('='*35)
print('{: ^35}'.format(''))
print('='*35)

peso = float(input('Qual seu peso em KG: '))
altura = float(input('Qual sua altura em M: '))
imc = float('{:.2f}'.format(peso/(altura**2)))

if imc < 18.5 :
    print('ABAIXO DO PESO')
elif imc >= 18.5 and imc < 25 :
    print('PESO IDEAL')
elif imc >= 25 and imc < 30 :
    print('SOBREPESO')
elif imc >= 30 and imc < 40 :
    print('OBESIDADE')
elif imc >= 40 :
    print('OBESIDADE MORBIDA')

