"""
Formatação baisca de strings
 s - string
 d - int
 f - float
 .<numero de digitos>f
 x e X - Hexadecimal 
 (Caractere)(><^)(quantidade)
 > - Esquerda
 < - Direita
 ^ - Centro
 = - Força o numero aa aparecer antes dos zeros 
 Sinal + ou -
 Ex.: 0>-100,.1f
 Conversion flags - !r !s !a
"""
variavel = 'ABC'
print(f'{variavel}')
print(f'{variavel: >10}')
print(f'{variavel: <10}.')
print(f'{variavel: ^10}.')
print(f'{1000.554546446:0=+10,.2f}')
print(f'O hexadecimal de 1500 é {1500:08X}')
print(f'{variavel!r}')
