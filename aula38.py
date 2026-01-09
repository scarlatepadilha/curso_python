"""
Repetições 
while (enquanto)
Executa uma ação enquanto uma condição for verdadeira
loop infinito -> Quando um código não tem fim
""" 
qtd_linhas = 5 
qtd_colunas = 5

linha = 1
while linha <= qtd_linhas: 
    coluna = 1 # reinicia a coluna para cada nova linha 
    while coluna <= qtd_colunas: # coluna é menor ou igual a quantidade de colunas
        print(f'({linha}, {coluna})', end=' ') # end=' ' -> para não pular linha
        coluna += 1
    print()
    linha += 1