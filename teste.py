"""
Faça um progra que pergunte a idade ao usuario e, baseando-se na idade descrito, 
exiba a saudação aproximada. Ex.
Criança 0-11, Adolescente 12-18 e Adulto >18;
"""

# nome=input("Digite seu nome:")
# idade = int(input("Digite a sua idade: "))

# if 0 <= idade <= 11:
#     print(f'Você é criança, {nome}.')
# elif 12 <= idade <= 18:
#     print(f'Você é um(a) adolecente, {nome}.')
# else:
#     print(f'Você é adulto(a), {nome}')
# += operador de incremento

nome = 'Ingrid Padilha'
tamanho_nome = len(nome)
indice = 0
novo_nome = '' # string vazia para concatenar as letras
while indice < tamanho_nome:
    novo_nome += nome[indice] + '*' # concatenar letra por letra com *  
    indice += 1
print(novo_nome)