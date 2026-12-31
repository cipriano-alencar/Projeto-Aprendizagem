print('='*30)
print(f'{'DESAFIO 070': ^30}')
print('='*30)

total = 0
menor = 0
maior = 0
cont = 0
maisdemil = 0
nomemenor = str
while True:
    continuar = 'h'
    cont += 1
    produto = str(input(f'Nome do {cont}° Produto: ')).title().strip()
    preco = float(input('Preço R$: '))
    if cont == 1:
        menor = preco
        nomemenor = produto
    total += preco
    if preco >= 1000:
        maisdemil += 1
    if preco < menor:
        nomemenor = produto
        menor = preco
    elif preco == menor and cont > 1:
        nomemenor = nomemenor + ", " + produto
        menor = preco
    while continuar != 'S' and continuar != "N":
        continuar =str(input('Quer continuar?[S/N]')).strip().upper()[0]
    if continuar == 'N':
        break

print('='*30)
print(f'O total da compra foi de R$:{total}')
print(f'Temos {maisdemil} produtos custando mais de R$:1000,00')
print(f'O produto mais barato foi {nomemenor} que custou R$:{menor}')