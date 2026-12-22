print('\033[1;31m=\033[m'*40)
print('\033[45;1;30m{: ^40}\033[m'.format('SOMADOR DE NÚMEROS'))
print('\033[1;31m=\033[m'*40)
n1 = int(input('\033[1;32mdigite um numero\033[m\033[1;31m: '))
n2 =int(input('\033[1;32mdigite outro numero\033[1;31m: '))
s = n1+n2
print('\033[1;34ma soma entre \033[1;31m{}\033[1;34m e \033[1;31m{}\033[1;34m é igual\033[1;31m:\033[1;32m {}'.format(n1, n2, s))
