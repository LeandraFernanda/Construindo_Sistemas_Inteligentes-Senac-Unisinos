""" Exercício 04 – Relatório de vendas
Utilizando os dados dos exercícios anteriores, desenvolva um relatório contendo os seguintes indicadores:

Total de unidades vendidas;
Média de unidades vendidas por jogo;
Faturamento total da loja;
Faturamento médio por registro;
Nome do jogo mais vendido;
Nome do jogo que gerou maior faturamento.
Armazene os resultados em um dicionário chamado relatorio.

Estrutura esperada:

relatorio = {
    "total_unidades": 0,
    "media_unidades": 0,
    "faturamento_total": 0,
    "faturamento_medio": 0,
    "jogo_mais_vendido": "",
    "jogo_maior_faturamento": ""
}
Os valores deverão ser calculados automaticamente pelo programa, utilizando os métodos do Pandas.

Após gerar o relatório, responda em um comentário no código:

O jogo mais vendido também foi o jogo que gerou maior faturamento? Por que esses resultados podem ser diferentes 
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

# Calculando o faturamento de cada jogo
df["faturamento"] = df["quantidade"] * df["preco"]

# Calculando os indicadores
total_unidades = df["quantidade"].sum()
print("=====================================================================")
media_unidades = df["quantidade"].mean()
print("=====================================================================")
faturamento_total = df["faturamento"].sum()
print("=====================================================================")
faturamento_medio = df["faturamento"].mean()
print("=====================================================================")
jogo_mais_vendido = df.loc[df["quantidade"].idxmax(), "jogo"]
print("=====================================================================")
jogo_maior_faturamento = df.loc[df["faturamento"].idxmax(), "jogo"]
print("=====================================================================")

# Criando o dicionário solicitado no exercício
relatorio = {
    "total_unidades": total_unidades,
    "media_unidades": media_unidades,
    "faturamento_total": faturamento_total,
    "faturamento_medio": faturamento_medio,
    "jogo_mais_vendido": jogo_mais_vendido,
    "jogo_maior_faturamento": jogo_maior_faturamento
}

# Exibindo o relatório
print("\n===== RELATÓRIO DE VENDAS =====")
print("=====================================================================")
for indicador, valor in relatorio.items():
    print(f"{indicador}: {valor}")

# Resposta da questão:
# O jogo mais vendido foi Terraria, com 15 unidades.
# O jogo que gerou maior faturamento foi EA Sports FC,
# com R$ 2.399,20.
# Os resultados podem ser diferentes porque o faturamento
# depende tanto da quantidade vendida quanto do preço do jogo.


