"""
 Interpolação basica de strings
 s - string
 d e i - int
 f - float
 x e X - Hexadecimal (ABCDEF0123456789)
"""
nome = 'Scar' 
preco = 1000.959866
variavel = '%s, o preço é R$%.2f' %(nome, preco)
print(variavel)
print('O hexadecimal %d é %08x' % (1500, 1500))