-- Stardew Pedia
-- Initial data: Events

INSERT OR IGNORE INTO "Events" ("event_id", "name", "season_id", "day_of_season", "image_path") VALUES
    -- Primavera (season_id = 1)
    (1, 'Festival do Ovo', 1, 13, NULL),
    (2, 'Dança das Flores', 1, 24, NULL),

    -- Verão (season_id = 2)
    (3, 'Luau', 2, 11, NULL),
    (4, 'Dança das Águas-Vivas da Lua', 2, 28, NULL),

    -- Outono (season_id = 3)
    (5, 'Feira de Stardew Valley', 3, 16, NULL),
    (6, 'Véspera dos Espíritos', 3, 27, NULL),

    -- Inverno (season_id = 4)
    (7, 'Festival do Gelo', 4, 8, NULL),
    (8, 'Mercado Noturno', 4, 15, NULL),
    (9, 'Mercado Noturno', 4, 16, NULL),
    (10, 'Mercado Noturno', 4, 17, NULL),
    (11, 'Festa da Estrela do Inverno', 4, 25, NULL);