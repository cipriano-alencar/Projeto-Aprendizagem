print('\033[1;31m{:=^60}'.format('\033[1;32mDESAFIO 024\033[1;31m'))
cidade = input('\033[1;32mDigite o nome da sua cidade: ')
Cidade = cidade.split()
Cidade = cidade.title()

print('\033[1;32mA sua cidade: \033[1;31m{} \033[1;32mcomeça com \033[1;31m{}' .format(Cidade, Cidade.split()[0]))
print('\033[1;32mComeça com "SANTO"?\033[1;31m{}'.format(Cidade.startswith('Santo') ))