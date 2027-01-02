
print('\033[1;31m{:=^44}'.format('DESAFIO 06'))
n = int(input('\033[1;34mDigite um numero: '))
print('\033[1;32mO dobro de\033[1;31m {} \033[1;32mé:\033[1;31m {}\033[1;32m\nO triplo de \033[1;31m{} \033[1;32mé: \033[1;31m{}\n\033[1;32mA raíz quadrada de\033[1;31m {} \033[1;32mé: \033[1;31m{:.4f}'.format(n, n*2, n, n*3, n, n**(1/2)))
print('\033[1;31m-'*22*2)