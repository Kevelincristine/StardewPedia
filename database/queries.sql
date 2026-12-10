
-- Stardew Pedia
-- queries.sql
-- Useful queries for the Stardew Pedia database
-- Database: SQLite

-- 1. CHARACTERS

-- 1.1. List all characters.
SELECT *
FROM Characters
ORDER BY name;


-- 1.2. Find a character by name.
SELECT *
FROM Characters
WHERE name = 'Abigail';

-- 1.3. List marriageable characters.
SELECT name, description
FROM Characters
WHERE marriageable = 1
ORDER BY name;

-- 2. GIFT PREFERENCES

-- 2.1. Find all gift preferences of a specific character.
SELECT
    c.name AS character,
    g.name AS gift,
    gp.preference_type
FROM Gift_Preferences gp
JOIN Characters c
    ON gp.character_id = c.character_id
JOIN Gifts g
    ON gp.gift_id = g.gift_id
WHERE c.name = 'Abigail'
ORDER BY
    CASE gp.preference_type
        WHEN 'loves' THEN 1
        WHEN 'likes' THEN 2
        WHEN 'dislikes' THEN 3
        WHEN 'hates' THEN 4
    END,
    g.name;


-- 2.2. Find all characters who love a specific gift.
SELECT
    c.name AS character,
    g.name AS gift
FROM Gift_Preferences gp
JOIN Characters c
    ON gp.character_id = c.character_id
JOIN Gifts g
    ON gp.gift_id = g.gift_id
WHERE g.name = 'Pérola'
AND gp.preference_type = 'loves'
ORDER BY c.name;


-- 2.3. Find the most loved gifts.
SELECT
    g.name AS gift,
    COUNT(*) AS characters_who_love_it
FROM Gift_Preferences gp
JOIN Gifts g
    ON gp.gift_id = g.gift_id
WHERE gp.preference_type = 'loves'
GROUP BY g.gift_id, g.name
ORDER BY characters_who_love_it DESC, g.name
LIMIT 10;

-- 2.4. Count preferences by type.
SELECT
    preference_type,
    COUNT(*) AS total
FROM Gift_Preferences
GROUP BY preference_type
ORDER BY total DESC;



-- 3. LOCATIONS AND RELATIONSHIPS

-- 3.2. Find the relationships of a specific character.
SELECT
    c1.name AS character,
    c2.name AS related_character,
    r.relationship_type
FROM Relationships r
JOIN Characters c1
    ON r.character_id_1 = c1.character_id
JOIN Characters c2
    ON r.character_id_2 = c2.character_id
WHERE c1.name = 'Alex'
   OR c2.name = 'Alex'
ORDER BY c2.name;

-- =====================================================
-- 4. CROPS AND SEASONS
-- =====================================================

-- 4.1. List all crops and their growing seasons.
SELECT
    c.name AS crop,
    c.growth_days,
    s.name AS season
FROM Crops c
JOIN Crop_Seasons cs
    ON c.crop_id = cs.crop_id
JOIN Seasons s
    ON cs.season_id = s.season_id
ORDER BY c.name, s.season_id;

-- 4.2. Find crops that can be planted in a specific season.
SELECT
    c.name AS crop,
    c.growth_days
FROM Crops c
JOIN Crop_Seasons cs
    ON c.crop_id = cs.crop_id
JOIN Seasons s
    ON cs.season_id = s.season_id
WHERE s.name = 'Spring'
ORDER BY c.growth_days, c.name;

-- 4.3. Find the crops with the shortest growing time.
SELECT
    name,
    growth_days
FROM Crops
ORDER BY growth_days, name
LIMIT 10;

-- 5. EVENTS


-- 5.1. List all events with their respective seasons.
SELECT
    e.name AS event,
    s.name AS season,
    e.day_of_season
FROM Events e
JOIN Seasons s
    ON e.season_id = s.season_id
ORDER BY s.season_id, e.day_of_season;


-- 5.2. Find events in a specific season.
SELECT
    e.name AS event,
    e.day_of_season
FROM Events e
JOIN Seasons s
    ON e.season_id = s.season_id
WHERE s.name = 'Summer'
ORDER BY e.day_of_season;


-- 6. INSERT

-- 6.1. Insert a new gift.
-- Example record for demonstrating INSERT.
INSERT OR IGNORE INTO Gifts (name, image_path)
VALUES ('Presente de teste - Stardew Pedia', NULL);

-- 7. UPDATE

-- 7.1. Update the name of the example gift.
UPDATE Gifts
SET name = 'Presente de teste atualizado'
WHERE gift_id = 9000;

-- 8. DELETE

-- 8.1. Delete the example gift.
DELETE FROM Gifts
WHERE gift_id = 9000;


-- I hope you enjoy :)
-- End of queries.sql

