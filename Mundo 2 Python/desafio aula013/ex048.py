print('\033[1;31m=-'*15)
print('\033[1;30;46m{:^30}\033[m'.format('DESAFIO 048'))
print('\033[1;31m=-\033[1;32m'*15)

s = int(0)
for c in range(1,501,2):
    if c%3 == 0:
        s = c + s


print('''\033[1;32mA soma de todos os numeros impares
que são divisivel por 3 é igual a \033[1;31m{}'''.format(s))
