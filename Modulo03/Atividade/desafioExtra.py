""" 5. Desafio extra – Consulta por categoria
Exercício opcional.

Desenvolva uma consulta que permita ao usuário informar uma categoria através do input().

O programa deverá apresentar:

Todos os jogos pertencentes à categoria informada;
Total de unidades vendidas nessa categoria;
Faturamento total dessa categoria.
Caso nenhum jogo seja encontrado, apresente uma mensagem informando o usuário.

Dica: para verificar se um DataFrame está vazio, utilize o atributo .empty.

if resultado.empty:
    print("Nenhum jogo encontrado.") 
    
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



# Mostrando as categorias disponíveis
print("===== CATEGORIAS DISPONÍVEIS =====")
print(df["categoria"].unique())

# Solicitando a categoria ao usuário
categoria_input = input("\nInforme a categoria desejada: ").strip()

# Filtrando os jogos
resultado = df[
    df["categoria"].str.lower() == categoria_input.lower()
]

# Verificando se encontrou algum jogo
if resultado.empty:
    print("\nNenhum jogo encontrado nessa categoria.")

else:
    print("\n===== JOGOS ENCONTRADOS =====")
    print(resultado)

    # Calculando o total de unidades
    total_unidades = resultado["quantidade"].sum()

    # Calculando o faturamento corretamente
    faturamento = (
        resultado["quantidade"] * resultado["preco"]
    ).sum()

    print("\n===== RESUMO DA CATEGORIA =====")
    print(f"Total de unidades vendidas: {total_unidades}")
    print(f"Faturamento total: R$ {faturamento:.2f}")