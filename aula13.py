nome = 'Scarlate Padilha '
altura = 1.67
peso = 57
imc = peso / (altura * altura)

#f-strings formatação de scripts 
linha_1 = f'{nome} tem {altura:.2f} de altura,' #.2f a quantidade de numero apos a virgula
linha_2 = f'pesa {peso} quilos e seu imc é:'
linha_3 = f'{imc:.2f}'

print(linha_1)
print(linha_2)
print(linha_3)