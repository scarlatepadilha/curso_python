"""
Introdução ao try/except
try -> tentar executar o codigo
except -> ocorreu algum erro ao tentar executar 
"""
numero_str = input('Vou dobrar o numero que você digitar: ')

try:
    print('STR:', numero_str)
    numero_float = float(numero_str)
    print('FLOAT:', numero_float)
    print(f'O dobro do {numero_str} é {numero_float * 2:.0f}')
except:
    print('Isso não é um numero')

# print(numero_str.isdigit()) #
# isdigit ele ira verificar se o usuario digitou apenas numero, sem ponto ou letra, caso contrario retorna false



# if numero_str.isdigit(): 
#     numero_float = float(numero_str)
#     print(f'O dobro do {numero_str} é {numero_float * 2:.0f}')
# else: 
#     print('Isso não é um numero')