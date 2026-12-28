#ESSE exercicio eu fiz de uma maneira diferente
#nao tinha entendido bem a proposta do professor
#por isso peguei a correção
resp = 'S'
media = 0
soma = 0
quant = 0
while resp == 'S':
    num = int(input('Digite um número: '))
    soma = soma + num
    quant = quant + 1
    if quant == 1:
        maior = num
        menor = num
    else:
        if num > maior :
            maior = num
        if num < menor :
            menor = num

    resp = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
media = soma/quant
print('Você digitou {} números e a media foi {} '.format(quant,media))
print('O maior valor foi {} e o menor foi {} '.format(maior,menor))


