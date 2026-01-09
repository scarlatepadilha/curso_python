"""Calculadora com while"""

# while True:
#     num1 = input('Digite o primeiro numero: ')
#     num2 = input('Digite o segundo numero: ')
#     operador = input('Digite o operador (+-*/): ')

#     if not num1.isnumeric() or not num2.isnumeric(): # isnumeric() verifica se é um numero
#         print('Voce precisa digitar numeros validos')
#         continue

#     num1 = float(num1)
#     num2 = float(num2)

#     if operador == '+':
#         print(num1 + num2)
#     elif operador == '-':
#         print(num1 - num2)
#     elif operador == '*':
#         print(num1 * num2)
#     elif operador == '/':
#         print(num1 / num2)
#     else:
#         print('Operador invalido')

#     sair = input('Deseja sair? [s]im: ').lower().startswith('s')   #lower() converte tudo para minusculo startswith verifica se começa com 's'
#     if sair:
#         break   


while True: 
    numero_1 = input('Digite o primeiro numero: ')
    numero_2 = input('Digite o segundo numero: ')
    operador = input('Digite o operador (+-*/): ')  
    
    numeros_validos = None  
    # num_1_float = 0 # inicializa as variaveis
    # num_2_float = 0
    try:
        num_1_float = float(numero_1)
        num_2_float = float(numero_2)
        numeros_validos = True
    except:
        numeros_validos = None

    if numeros_validos is None:
        print('Um ou ambos os numeros digitados são invalidos.')
        continue

    operadores_permitidos = '+-*/'
    
    if operador not in operadores_permitidos:
        print('Operador invalido.')
        continue    

    if len(operador) > 1:
        print('Digite apenas um operador.')
        continue   

    print('Realizando sua conta. Confira o resultado abaixo:')

    if operador == '+':
        print(f'{num_1_float} + {num_2_float}=', num_1_float + num_2_float)
    elif operador == '-':
        print(f'{num_1_float} - {num_2_float}=', num_1_float - num_2_float)
    elif operador == '*':
        print(f'{num_1_float} * {num_2_float}=', num_1_float * num_2_float)
    elif operador == '/':
        print(f'{num_1_float} / {num_2_float}=', num_1_float / num_2_float)
    else:
        print('Nunca devia chegar aqui.')

    sair = input ('Deseja sair? [s]im: ').lower().startswith('s')

    if sair is True:
        break