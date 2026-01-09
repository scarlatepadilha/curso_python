""" 
Iterando strings com while
Fazer um exercicio onde em cada letra do nome seja exibida um * na tela 
ex: s*c*a*r*l*a*t*e*
"""
#       0123456789012345
nome = 'Scarlate Padilha' # iteraveis
tamanho_nome = len(nome)
indice = 0     
novo_nome = '' # string vazia para concatenar as letras
while indice < tamanho_nome:  
    novo_nome += nome[indice] + '*'  
    indice += 1 
print(novo_nome)    