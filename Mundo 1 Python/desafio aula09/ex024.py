print('{:=^60}'.format('DESAFIO 024'))
cidade = input('Digite o nome da sua cidade: ')
Cidade = cidade.split()
Cidade = cidade.title()

print('A sua cidade: {} começa com {}' .format(Cidade, Cidade.split()[0]))
print('Começa com "SANTO"?{}'.format(Cidade.startswith('Santo') ))
