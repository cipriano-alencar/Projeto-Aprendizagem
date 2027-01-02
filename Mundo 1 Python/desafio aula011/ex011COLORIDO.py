
print('\033[1;31m{:=^44}'.format('\033[1;32mDESAFIO 011\033[1;31m'))

h = float(input('\033[1;34mQual a altura da parede em metros? '))
l = float(input('\033[1;34mQual a largura da parede em metros? '))
rendimento = float(input('\033[1;34m1 litro de tinta cobre quantos M²? '))
a = h*l
tinta = float(a/rendimento)

print('\033[1;31m-'*44)
print('\033[1;32mSua parede tem \033[1;31m{}\033[1;32m X \033[1;31m{}'.format(h, l))
print('\033[1;32mSua parede tem:\033[1;31m',a,'\033[1;32mM²')
print('\033[1;32mPara a area de \033[1;31m{}\033[1;32m M² são necessario:\n\033[1;31m{:.2f}\033[1;32m {}'.format(a, tinta, 'LITROS DE TINTA'))
print('\033[1;31m-'*44)
print('\033[1;31m='*50)
print('\033[1;37mOBS: o rendimento de litros por metros quadrados\nestá localizado no rotulo da embalagem ')
print('\033[1;31m='*50)
