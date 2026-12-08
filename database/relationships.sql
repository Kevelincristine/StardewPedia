-- Stardew Pedia
-- Initial data: Relationships

INSERT OR IGNORE INTO "Relationships" ("character_id_1", "character_id_2", "relationship_type") VALUES
    -- Família de Alex (1), Evelyn (17) e George (19)
    (1, 17, 'Neto / Avó'),
    (1, 19, 'Neto / Avô'),
    (17, 19, 'Cônjuges'),

    -- Família de Sam (4), Jodi (22), Kent (23) e Vincent (33)
    (4, 22, 'Filho / Mãe'),
    (4, 23, 'Filho / Pai'),
    (4, 33, 'Irmãos'),
    (22, 23, 'Cônjuges'),
    (22, 33, 'Mãe / Filho'),
    (23, 33, 'Pai / Filho'),

    -- Família de Sebastian (5), Maru (11), Demetrius (16) e Robin (31)
    (5, 11, 'Meio-irmãos'),
    (5, 16, 'Enteado / Padrasto'),
    (5, 31, 'Filho / Mãe'),
    (11, 16, 'Filha / Pai'),
    (11, 31, 'Filha / Mãe'),
    (16, 31, 'Cônjuges'),

    -- Família e amigos no Rancho da Marnie: Shane (6), Jas (21) e Marnie (28)
    (6, 21, 'Padrinho / Afilhada'),
    (6, 28, 'Sobrinho / Tia'),
    (21, 28, 'Sobrinha / Tia'),

    -- Família de Abigail (7), Caroline (14) e Pierre (30)
    (7, 14, 'Filha / Mãe'),
    (7, 30, 'Filha / Pai'),
    (14, 30, 'Cônjuges'),

    -- Irmãs Emily (8) e Haley (9), e amizade com Sandy (32)
    (8, 9, 'Irmãs'),
    (8, 32, 'Amigas'),

    -- Família de Penny (12) e Pam (29)
    (12, 29, 'Filha / Mãe'),

    -- Outras conexões conhecidas e amizades
    (8, 15, 'Admiração não correspondida'),
    (12, 21, 'Professora / Aluna'),
    (12, 33, 'Professora / Aluno'),
    (21, 33, 'Melhores amigos'),
    (38, 41, 'Companheiros da Guilda');