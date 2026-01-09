"""
Faça um programa que peça para o usuario digitar um numero inteiro, 
informe se esse número é par ou impar. Caso o usuario não digite um número
inteiro, informe que não é um numero inteiro.
"""
#Minha solução 
# entrada = input("Digite um número inteiro: ")

"""
input() lê o que o usuário digita no teclado
Esse valor é sempre um texto (string)
A variável entrada armazena esse text
"""

# try:
#     numero = int(entrada)

#     if numero % 2 == 0:
#         print("O número é par.")
#     else:
#         print("O número é ímpar.")

# except ValueError:
#     print("Isso não é um número inteiro.")


#Resolução do professor
# entrada = input('Digite um número: ')
# if entrada.isdigit():
#     entrada_int = int(entrada)
#     par_impar = entrada_int % 2 == 0
#     par_impar_texto = 'ímpar'

#     if par_impar:
#         par_impar_texto = 'par'

#     print(f'O número {entrada_int} é {par_impar_texto}')
# else:
#     print('Você não digitou um número inteiro')


"""
Esse código só roda se ocorrer um erro no try.
ValueError acontece quando o Python não consegue converter o texto para inteiro.
Exemplo de erro:
Usuário digita "oi"
Nesse caso, o programa mostra a mensagem:
"Isso não é um número inteiro."
"""

"""
Faça um progra que pergunte a hora ao usuario e, baseando-se no horario descrito, 
exiba a saudação aproximada. Ex.
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23;
"""
# hora = int(input("Digite a hora (0 a 23): "))

# if  0 <= hora <= 11:
#     print('Bom dia')
# elif 12 <= hora <=17:
#     print('Boa tarde')
# elif 18 <= hora <= 23:
#     print('Boa noite')
# else:
#     print('Horario invalido, digite um horario entre 0-23')

# Solução do professo 

# entrada = input('Digite a hora em números inteiros: ')

# try:
#     hora = int(entrada)

#     if hora >= 0 and hora <= 11:
#         print('Bom dia')
#     elif hora >= 12 and hora <= 17:
#         print('Bom tarde')
#     elif hora >= 18 and hora <= 23:
#         print('Bom noite')
#     else:
#         print('Não conheço essa hora')
# except:
#     print('Por favor, digite apenas números inteiros')

"""
Faça um programa que peça o primeiro nome do usuario. Se o nome tiver 4 letras
menos, escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva 
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande".
"""

# nome = input("Digite seu primeiro nome: ")
# tamanho = len(nome)

# if tamanho <= 4: 
#     print('Seu nome é curto')
# elif 5 <= tamanho <= 6:
#     print('Seu nome é normal')
# else:
#     print("Seu nome é muito grande")


# Solução professor 
nome = input('Digite seu nome: ')
tamanho_nome = len(nome)

if tamanho_nome > 1:
    if tamanho_nome <= 4:
        print('Seu nome é curto')
    elif tamanho_nome >= 5 and tamanho_nome <= 6:
        print('Seu nome é normal')
    else:
        print('Seu nome é muito grande')
else:
    print('Digite mais de uma letra.')