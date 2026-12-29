print('\033[1;33m-'*30)
print(f'\033[1;30;45m{'DESAFIO 069': ^30}\033[m')
print('\033[1;33m-'*30)
resposta = 'S'
idade = str
sexo = 'h'
homem = 0
total = 0
mulher = 0
todos = 0
while True:
    if resposta == 'S':
        print('=' * 30)
        print('CADASTRE UMA PESSOA')
        print('=' * 30)
        while type(idade) != int :
            idade = int(input('Quantos anos tem? '))

        while sexo != 'F' and sexo != 'M':
            sexo = str(input('Qual seu sexo? [M/F]')).upper().strip()[0]
        print('=' * 30)
        total = total + 1
        if sexo == 'M':
            homem = homem + 1
        if sexo == 'F' and idade <= 18:
            mulher = mulher + 1
        if idade >= 18:
            todos += 1
        idade = str
        sexo = 'h'
        resposta = 'h'
        while resposta != "S" and resposta != 'N':
            resposta = str(input('Quer continuar? [S/N] ')).upper().strip()[0]


    else:

        print(f'Total de pessoas com mais de 18 anos : {todos}')
        print(f'Ao total temo {homem} homens cadastrados')
        print(f'E temos {mulher} mulher com menos de 20 anos')

        break

