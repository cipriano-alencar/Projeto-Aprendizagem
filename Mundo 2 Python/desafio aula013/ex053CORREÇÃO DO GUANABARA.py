#=============================================
#Eu consegui fazer esse exercicio, porém...
#A solução do guanabara foi meio diferente
#=============================================
frase = str(input('Digite uma frase: ')).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)

inverso = ''
for letra in range(len(junto)-1,-1,-1):
    inverso = inverso + junto[letra]

print('O inverso de {} é {} '.format(junto,inverso))
if inverso == junto :
    print('Temos um palíndromo!')
else:
    print('A frase digitada não é um palíndromo!')
