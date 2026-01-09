"""
Fatiamento de strings
0123456789
Olá mundo
-987654321
Fatiamento [i:f:p] [::]
Obs.: a função len retorna a quantidade 
de caracteres da string
"""
variavel = 'Olá mundo'
print(variavel[-4])
print(variavel[4:7])
print(variavel[:5]) #o espaço vazio entende que pode pegar da primeira caracter ate 5
print(variavel[-8:-2])
print(len(variavel)) #essa string tem 9 caracteres, e len informa a quantidade de caracter
print(variavel[0:9:2]) # 0 é o inicio da str, 9 é a quantidade e 2 é ele pulando de 2 em dois
print(variavel[::-1]) # os espaços null é porque ele entende quando inicia (1) e até onde vai(9), o -1 ira inverter, contar negativo
