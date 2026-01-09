# Operadores in e not in
# Strings são iteráveis
# 0 1 2 3 4 5 6 7 
# S c a r l a t e
# -8-7-6-5-4-3-2-1
# nome = 'Scarlate'
# # print(nome[3])
# # print(nome[-5])
# print('Scar' in nome)
# print('I' in nome)
# print(10 * '-')
# print('Scar' not in nome)
# print('zero' not in nome)

nome = input('Digite seu nome: ')
encontrar = input('Digite o que deseja encontrar: ')

if encontrar in nome:
    print(f'{encontrar} está em {nome}')
else:
    print(f'{encontrar} não está em {nome}')