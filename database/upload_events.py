
import sqlite3

# Conectar ao banco
conn = sqlite3.connect("stardew_pedia.db")
cursor = conn.cursor()

# Atualizar imagens dos eventos
cursor.execute("""
UPDATE Events
SET image_path = CASE event_id
    WHEN 1 THEN 'https://stardewvalleywiki.com/Special:FilePath/Egg_Festival.png'
    WHEN 2 THEN 'https://stardewvalleywiki.com/Special:FilePath/Flower_Dance.png'
    WHEN 3 THEN 'https://stardewvalleywiki.com/Special:FilePath/Luau.png'
    WHEN 4 THEN 'https://stardewvalleywiki.com/Special:FilePath/Dance_of_the_Moonlight_Jellies.png'
    WHEN 5 THEN 'https://stardewvalleywiki.com/Special:FilePath/Stardew_Valley_Fair.png'
    WHEN 6 THEN 'https://stardewvalleywiki.com/Special:FilePath/Spirit%27s_Eve.png'
    WHEN 7 THEN 'https://stardewvalleywiki.com/Special:FilePath/Festival_of_Ice.png'
    WHEN 8 THEN 'https://stardewvalleywiki.com/Special:FilePath/Night_Market.png'
    WHEN 9 THEN 'https://stardewvalleywiki.com/Special:FilePath/Night_Market.png'
    WHEN 10 THEN 'https://stardewvalleywiki.com/Special:FilePath/Night_Market.png'
    WHEN 11 THEN 'https://stardewvalleywiki.com/Special:FilePath/Feast_of_the_Winter_Star.png'
END
WHERE event_id BETWEEN 1 AND 11;
""")

conn.commit()

print("Imagens dos eventos atualizadas!")

# Conferir resultados
cursor.execute("""
SELECT event_id, name, image_path
FROM Events
ORDER BY event_id
""")

for event in cursor.fetchall():
    print(event)

conn.close()
