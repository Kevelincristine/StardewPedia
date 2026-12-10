
import sqlite3
from pathlib import Path

# Caminho do banco de dados
DB_PATH = Path(__file__).with_name("stardew_pedia.db")

# Links das imagens dos locais
updates = [
    ("https://stardewvalleywiki.com/Special:FilePath/Standard_Farm.png", "A Fazenda"),
    ("https://stardewvalleywiki.com/Special:FilePath/CaveFruitBats.png", "A Caverna"),
    ("https://stardewvalleywiki.com/Special:FilePath/Bus_stop.jpg", "Ponto de Ônibus"),
    ("https://stardewvalleywiki.com/Special:FilePath/The_Tunnel.jpg", "O Túnel"),
    ("https://stardewvalleywiki.com/Special:FilePath/BackwoodsForageLocations.png", "Fundos (Backwoods)"),
    ("https://stardewvalleywiki.com/Special:FilePath/Pelican_Town.png", "Praça Central e Casas"),
    ("https://stardewvalleywiki.com/Special:FilePath/Pierre%27s_General_Store.png", "Armazém do Pierre"),
    ("https://stardewvalleywiki.com/Special:FilePath/JojaMart.png", "JojaMart"),
    ("https://stardewvalleywiki.com/Special:FilePath/Stardrop_Saloon.png", "Saloon Fruta Estrela"),
    ("https://stardewvalleywiki.com/Special:FilePath/Harvey%27s_Clinic.png", "Clínica do Harvey"),
    ("https://stardewvalleywiki.com/Special:FilePath/Community_Center.png", "Centro Comunitário"),
    ("https://stardewvalleywiki.com/Special:FilePath/Museum.png", "Museu e Biblioteca"),
    ("https://stardewvalleywiki.com/Special:FilePath/Blacksmith.png", "Ferreiro"),
    ("https://stardewvalleywiki.com/Special:FilePath/Fixed_sewer_gate.png", "Esgoto"),
    ("https://stardewvalleywiki.com/Special:FilePath/Bookseller.png", "Vendedor de Livros"),
    ("https://stardewvalleywiki.com/Special:FilePath/CindersapForest.png", "Floresta Cinzaseiva"),
    ("https://stardewvalleywiki.com/Special:FilePath/Ranch.png", "Rancho da Marnie"),
    ("https://stardewvalleywiki.com/Special:FilePath/Leah%27s_Cottage.png", "Cabana da Leah"),
    ("https://stardewvalleywiki.com/Special:FilePath/Wizzard_tower.gif", "Torre do Mago"),
    ("https://stardewvalleywiki.com/Special:FilePath/Secret_Woods.png", "Bosque Secreto"),
    ("https://stardewvalleywiki.com/Special:FilePath/Traveling_Cart.png", "Carrinho de Viagem"),
    ("https://stardewvalleywiki.com/Special:FilePath/Hat_Shop.png", "Casa Abandonada"),
    ("https://stardewvalleywiki.com/Special:FilePath/Mastery_Cave.png", "Caverna de Maestria"),
    ("https://stardewvalleywiki.com/Special:FilePath/Beach.png", "A Praia"),
    ("https://stardewvalleywiki.com/Special:FilePath/Fish_Shop.png", "Peixaria"),
    ("https://stardewvalleywiki.com/Special:FilePath/Elliott%27s_Cabin.png", "Cabana do Elliott"),
    ("https://stardewvalleywiki.com/Special:FilePath/Tide_Pools.png", "Lado Leste da Praia"),
    ("https://stardewvalleywiki.com/Special:FilePath/Mountain.png", "As Montanhas"),
    ("https://stardewvalleywiki.com/Special:FilePath/Carpenter%27s_Shop.png", "Carpintaria"),
    ("https://stardewvalleywiki.com/Special:FilePath/The_Mines.png", "As Minas"),
    ("https://stardewvalleywiki.com/Special:FilePath/Adventurer%27s_Guild.png", "Guilda dos Aventureiros"),
    ("https://stardewvalleywiki.com/Special:FilePath/Quarry.png", "Pedreira"),
    ("https://stardewvalleywiki.com/Special:FilePath/Railroad.png", "Estação de Trem e Spa"),
    ("https://stardewvalleywiki.com/Special:FilePath/Witch%27s_Swamp.png", "Pântano da Bruxa"),
    ("https://stardewvalleywiki.com/Special:FilePath/Calico_Desert.png", "O Deserto"),
    ("https://stardewvalleywiki.com/Special:FilePath/Skull_Cavern.png", "Caverna da Caveira"),
    ("https://stardewvalleywiki.com/Special:FilePath/Oasis.png", "Oásis"),
    ("https://stardewvalleywiki.com/Special:FilePath/Desert_Trader.png", "Comerciante do Deserto"),
    ("https://stardewvalleywiki.com/Special:FilePath/Ginger_Island.png", "Ilha Gengibre"),
    ("https://stardewvalleywiki.com/Special:FilePath/Island_Farmhouse.png", "Fazenda da Ilha e Escritório de Campo"),
    ("https://stardewvalleywiki.com/Special:FilePath/Volcano_Dungeon.png", "Masmorra do Vulcão"),
    ("https://stardewvalleywiki.com/Special:FilePath/Ginger_Island.png", "Selva, Resort da Praia, Enseada dos Piratas e Sala das Nozes do Sr. Qi"),
]

def atualizar_imagens():
    if not DB_PATH.exists():
        print(f"Banco de dados não encontrado: {DB_PATH}")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    atualizados = 0
    nao_encontrados = []

    try:
        for link, nome in updates:
            cursor.execute(
                """
                UPDATE Locations
                SET image_path = ?
                WHERE name = ?
                """,
                (link, nome)
            )

            if cursor.rowcount > 0:
                atualizados += cursor.rowcount
                print(f"[OK] {nome}")
            else:
                nao_encontrados.append(nome)
                print(f"[NÃO ENCONTRADO] {nome}")

        conn.commit()

        print("\n===== RESULTADO =====")
        print(f"Total de atualizações: {atualizados}")
        print(f"Total não encontrado: {len(nao_encontrados)}")

    except sqlite3.Error as erro:
        conn.rollback()
        print(f"Erro ao atualizar o banco: {erro}")

    finally:
        conn.close()


if __name__ == "__main__":
    atualizar_imagens()
