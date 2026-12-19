
print('{:=^44}'.format('DESAFIO 011'))

h = float(input('Qual a altura da parede em metros? '))
l = float(input('Qual a largura da parede em metros? '))
rendimento = float(input('1 litro de tinta cobre quantos M²? '))
a = h*l
tinta = float(a/rendimento)

print('-'*44)
print('Sua parede tem {}X{}'.format(h, l))
print('Sua parede tem:',a,'M²')
print('Para a area de {} M² são necessario:\n{:.2f} {}'.format(a, tinta, 'LITROS DE TINTA'))
print('-'*44)
print('='*50)
print('OBS: o rendimento de litros por metros quadrados\nestá localizado no rotulo da embalagem ')
print('='*50)
