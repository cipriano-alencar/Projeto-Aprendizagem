#esse eu consegui, porém eu precisei fazer
#uma gambiarra para dar certo, presisei usar um if
#para nao somar o ultimo termo na contagem
num = 0
cont = 0
soma = 0
num = int(input('digite um numero [999 para PARAR]: '))
while num != 999 :
    soma += num
    cont += 1
    num = int(input('digite um numero [999 para PARAR]: '))
print('Você digitou {} números e a soma entre eles foi {} '.format(cont, soma))

