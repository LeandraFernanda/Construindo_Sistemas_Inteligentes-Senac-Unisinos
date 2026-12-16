""" Exercício 01 – Explorando e manipulando os dados
Utilizando o DataFrame df, realize as seguintes operações:

Exiba a quantidade de registros (linhas) existentes;
Exiba o nome e o preço do primeiro jogo;
Adicione um novo jogo de sua escolha ao DataFrame;
Altere o preço do Minecraft para R$ 89,90;
Crie uma nova lista contendo somente os nomes dos jogos cadastrados.
Todas as alterações deverão ser realizadas através do código, sem modificar manualmente a lista vendas fornecida.

Utilize os dados atualizados nos próximos exercícios 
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

# Exiba a quantidade de registros (linhas) existentes
print(f"Quantidade de registros: {len(df)}")

# Exiba o nome e o preço do primeiro jogo
print(f"Primeiro jogo: {df.iloc[0]['jogo']}, Preço: R$ {df.iloc[0]['preco']:.2f}")

# Adicione um novo jogo de sua escolha ao DataFrame
novo_jogo = {"jogo": "God of War", "categoria": "Ação", "quantidade": 6, "preco": 199.90}
df = pd.concat([df, pd.DataFrame([novo_jogo])], ignore_index=True)

# Altere o preço do Minecraft para R$ 89,90
df.loc[df['jogo'] == 'Minecraft', 'preco'] = 89.90

# Crie uma nova lista contendo somente os nomes dos jogos cadastrados
nomes_dos_jogos = df['jogo'].tolist()
print(f"Nomes dos jogos: {nomes_dos_jogos}")
