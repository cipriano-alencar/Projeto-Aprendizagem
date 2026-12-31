from unicodedata import numeric

print('='*30)
print(f'{'DESAFIO 071': ^30}')
print('='*30)
nota1 = 0
nota10 = 0
nota20 = 0
nota50 = 0

print(f'{'BANCO': ^30}')
while True:
    valor = (input("Que valor deseja sacar? R$: "))
    if valor.isnumeric() != True:
        print('Digite um valor inteiro')
    else:
        valor = int(valor)
        break
while True:
    if valor % 50 == 0:
        nota50 = valor / 50
        valor = valor % 50

    elif valor >= 50 :
        if valor % 50 != 0:
         nota50 = valor // 50
         valor = valor % 50
        elif valor % 50 == 0:
            nota50 = valor / 50
            valor = valor % 50
    if valor == 0:
        break
    if valor % 20 == 0:
        nota20 = valor / 20
        valor = valor % 20
    elif valor >= 20:
        if valor % 20 != 0:
            nota20 = valor // 20
            valor = valor % 20
        elif valor % 20 == 0:
            nota20 = valor / 20
            valor = valor % 20
    if valor == 0:
        break
    if valor % 10 == 0:
        nota10 = valor // 10
        valor = valor % 10
    if valor == 0:
        break
    elif valor >= 10 :
        if valor % 10 == 0:
            nota10 = valor / 10
            valor = valor % 10
        elif valor % 10 != 0:
            nota10 = valor // 10
            valor = valor % 10
    if valor == 0:
        break
    if valor % 1 == 0:
        nota1 = nota1 // 1
        valor = valor % 1
    elif valor >= 1:
        if valor % 1 == 0:
            nota1 = valor / 1
            valor = valor % 1
        elif valor % 1 != 0:
            nota1 = nota1 // 1
            valor = valor % 1

    if valor == 0:
        break
nota1 = int(nota1)
nota10 = int(nota10)
nota20 = int(nota20)
nota50 = int(nota50)
print(f'{'BANCO': ^30}')
print('='*30)
if nota50 > 0:
    print(f'Total de {nota50} cédulas de R$:50,00')
if nota20 > 0:
    print(f'Total de {nota20} cédulas de R$:20,00')

if nota10 > 0:
    print(f'Total de {nota10} cédulas de R$:10,00')

if nota1 > 0:
    print(f'Total de {nota1} cédulas de R$:1,00')

print('='*30)
print('Volte sempre ao Banco! Tenha um bom dia!')
