""" Exercício 02 – Filtrando informações
A GameStore deseja realizar algumas consultas em seus registros.

Crie um novo DataFrame para cada uma das seguintes consultas:

Jogos pertencentes à categoria RPG;
Jogos com preço inferior a R$ 100,00;
Jogos que venderam pelo menos 10 unidades;
Jogos da categoria RPG com preço superior a R$ 180,00.
Cada DataFrame deverá armazenar as linhas completas que atendam às respectivas condições.

Apresente os resultados de maneira organizada, identificando com um print() o que cada resultado representa.

Atenção: o DataFrame original (df) não deverá ser modificado durante a filtragem 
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

#criar um novo dataframe para cada consulta
df_rpg = df[df['categoria'] == 'RPG']
df_preco_inferior_100 = df[df['preco'] < 100]
df_vendas_10_unidades = df[df['quantidade'] >= 10]
df_rpg_preco_superior_180 = df[(df['categoria'] == 'RPG') & (df['preco'] > 180)]

# Exibir os resultados
print("Jogos pertencentes à categoria RPG:")
print(df_rpg)
print("\nJogos com preço inferior a R$ 100,00:")
print(df_preco_inferior_100)
print("\nJogos que venderam pelo menos 10 unidades:")
print(df_vendas_10_unidades)
print("\nJogos da categoria RPG com preço superior a R$ 180,00:")
print(df_rpg_preco_superior_180)

