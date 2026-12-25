#======================================
#Meu erro foi ter achado que era para contar ate 10
#nao tinha reparado que era 10 termos
#======================================


primeiro = int(input(('Primeiro termo: ')))
razao = int(input(('Razão: ')))
decimo = primeiro + (10-1)*razao
for c in range(primeiro,decimo + razao,razao):
    print('{}'.format(c),end="-> ")
print('ACABOU..')