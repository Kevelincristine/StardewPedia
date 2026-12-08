-- Stardew Pedia
-- Initial data: Crop_Seasons
-- Seasons: 1 = Spring, 2 = Summer, 3 = Fall, 4 = Winter

INSERT OR IGNORE INTO "Crop_Seasons" ("crop_id", "season_id") VALUES
    -- Primavera (1)
    (1, 1),   -- Chirívia
    (2, 1),   -- Alho
    (3, 1),   -- Cenoura
    (4, 1),   -- Batata
    (5, 1),   -- Couve
    (6, 1),   -- Tulipa
    (7, 1),   -- Jasmim-azul
    (8, 1),   -- Arroz não Moído
    (9, 1),   -- Morango
    (10, 1),  -- Vagem
    (11, 1),  -- Couve-flor
    (12, 1),  -- Ruibarbo

    -- Verão (2)
    (13, 2),  -- Trigo
    (14, 2),  -- Pimenta
    (15, 2),  -- Abobrinha de Verão
    (16, 2),  -- Rabanete
    (17, 2),  -- Papoula
    (18, 2),  -- Girassol
    (19, 2),  -- Spangle de Verão
    (20, 2),  -- Repolho Roxo
    (21, 2),  -- Lúpulo
    (22, 2),  -- Tomate
    (23, 2),  -- Melão
    (24, 2),  -- Mirtilo
    (25, 2),  -- Carambola
    (26, 2),  -- Milho

    -- Outono (3)
    (27, 3),  -- Acelga Chinesa
    (28, 3),  -- Berinjela
    (29, 3),  -- Beterraba
    (30, 3),  -- Amaranto
    (31, 3),  -- Oxicoco
    (32, 3),  -- Alcachofra
    (33, 3),  -- Brócolis
    (34, 3),  -- Uva
    (35, 3),  -- Inhame
    (36, 3),  -- Rosa-de-fada
    (37, 3),  -- Abóbora

    -- Inverno (4)
    (38, 4),  -- Melão-Poeiro

    -- Lavouras multissazonais (IDs 39 a 46)
    -- Grão de Café (39): Primavera e Verão
    (39, 1),
    (39, 2),

    -- Cacto (40): sem estação externa fixa (cresce na estufa/vaso interno; sem vínculo com 1-4)

    -- Abacaxi (41): Verão
    (41, 2),

    -- Fruta Antiga (42): Primavera, Verão e Outono
    (42, 1),
    (42, 2),
    (42, 3),

    -- Bagas de Gema Doce (43): Outono
    (43, 3),

    -- Raiz de Taro (44): Primavera e Verão
    (44, 1),
    (44, 2),

    -- Fruta Qi (45): Primavera, Verão e Outono
    (45, 1),
    (45, 2),
    (45, 3),

    -- Fibra (46): Primavera, Verão e Outono (em estufa/Ilha Gengibre funciona em todas as estações)
    (46, 1),
    (46, 2),
    (46, 3);