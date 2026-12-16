""" Exercício 03 – Calculando o faturamento
Para descobrir quanto cada jogo gerou em vendas, utilize a seguinte fórmula:

Faturamento = Quantidade * Preço

Crie uma nova coluna chamada faturamento no DataFrame, calculando o valor para todas as linhas de uma só vez.

Exemplo de como a primeira linha ficará após a atualização:

         jogo categoria  quantidade   preco  faturamento
0  Elden Ring       RPG           5  249.90      1249.50
Após realizar essa operação, apresente apenas as colunas jogo e faturamento de todos os jogos. 
"""

import pandas as pd

vendas = [
    {"jogo": "Elden Ring", "categoria": "RPG", "quantidade": 5, "preco": 249.90},
    {"jogo": "Minecraft", "categoria": "Sandbox", "quantidade": 12, "preco": 99.90},
    {"jogo": "Resident Evil 4", "categoria": "Terror", "quantidade": 4, "preco": 199.90},
    {"jogo": "Baldur's Gate 3", "categoria": "RPG", "quantidade": 7, "preco": 199.90},
    {"jogo": "EA Sports FC", "categoria": "Esporte", "quantidade": 8, "preco": 299.90},
    {"jogo": "Terraria", "categoria": "Sandbox", "quantidade": 15, "preco": 29.90},
    {"jogo": "Dark Souls III", "categoria": "RPG", "quantidade": 3, "preco": 159.90},
    {"jogo": "Silent Hill 2", "categoria": "Terror", "quantidade": 6, "preco": 249.90},
    {"jogo": "Stardew Valley", "categoria": "Simulacao", "quantidade": 10, "preco": 24.90},
    {"jogo": "Cyberpunk 2077", "categoria": "RPG", "quantidade": 9, "preco": 199.90},
    {"jogo": "Forza Horizon 5", "categoria": "Corrida", "quantidade": 4, "preco": 249.90},
    {"jogo": "Hades", "categoria": "Roguelike", "quantidade": 11, "preco": 73.90}
]

df = pd.DataFrame(vendas)

#quantascada jogo gerou em vendas
df['faturamento'] = df['quantidade'] * df['preco']

# Exibir apenas as colunas jogo e faturamento
print(df[['jogo', 'faturamento']])

#apresentar apenas as colunas jogo e faturamento de todos os jogos
df_faturamento = df[['jogo', 'faturamento']]
print(df_faturamento)