#=======================================
#eu consegui fazer esse exercicio numa boa
#só fiz a correção pq o guanabara aumento alguns elementos no exercicio
#=======================================

soma = int(0)
cont = 0
for c in range(1,501,2):
    if c%3 == 0:
        soma = c + soma
        cont = cont + 1
print('A soma de todos os {} valores solicitados é {}'.format(cont,soma))



