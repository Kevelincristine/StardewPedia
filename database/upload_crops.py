
import sqlite3

# Conectar ao banco
conn = sqlite3.connect("stardew_pedia.db")
cursor = conn.cursor()

# Atualizar imagens das plantações
cursor.execute("""
UPDATE Crops
SET image_path = CASE crop_id
    WHEN 1 THEN 'https://stardewvalleywiki.com/Special:FilePath/Parsnip.png'
    WHEN 2 THEN 'https://stardewvalleywiki.com/Special:FilePath/Garlic.png'
    WHEN 3 THEN 'https://stardewvalleywiki.com/Special:FilePath/Carrot.png'
    WHEN 4 THEN 'https://stardewvalleywiki.com/Special:FilePath/Potato.png'
    WHEN 5 THEN 'https://stardewvalleywiki.com/Special:FilePath/Kale.png'
    WHEN 6 THEN 'https://stardewvalleywiki.com/Special:FilePath/Tulip.png'
    WHEN 7 THEN 'https://stardewvalleywiki.com/Special:FilePath/Blue_Jazz.png'
    WHEN 8 THEN 'https://stardewvalleywiki.com/Special:FilePath/Unmilled_Rice.png'
    WHEN 9 THEN 'https://stardewvalleywiki.com/Special:FilePath/Strawberry.png'
    WHEN 10 THEN 'https://stardewvalleywiki.com/Special:FilePath/Green_Bean.png'
    WHEN 11 THEN 'https://stardewvalleywiki.com/Special:FilePath/Cauliflower.png'
    WHEN 12 THEN 'https://stardewvalleywiki.com/Special:FilePath/Rhubarb.png'
    WHEN 13 THEN 'https://stardewvalleywiki.com/Special:FilePath/Wheat.png'
    WHEN 14 THEN 'https://stardewvalleywiki.com/Special:FilePath/Hot_Pepper.png'
    WHEN 15 THEN 'https://stardewvalleywiki.com/Special:FilePath/Summer_Squash.png'
    WHEN 16 THEN 'https://stardewvalleywiki.com/Special:FilePath/Radish.png'
    WHEN 17 THEN 'https://stardewvalleywiki.com/Special:FilePath/Poppy.png'
    WHEN 18 THEN 'https://stardewvalleywiki.com/Special:FilePath/Sunflower.png'
    WHEN 19 THEN 'https://stardewvalleywiki.com/Special:FilePath/Summer_Spangle.png'
    WHEN 20 THEN 'https://stardewvalleywiki.com/Special:FilePath/Red_Cabbage.png'
    WHEN 21 THEN 'https://stardewvalleywiki.com/Special:FilePath/Hops.png'
    WHEN 22 THEN 'https://stardewvalleywiki.com/Special:FilePath/Tomato.png'
    WHEN 23 THEN 'https://stardewvalleywiki.com/Special:FilePath/Melon.png'
    WHEN 24 THEN 'https://stardewvalleywiki.com/Special:FilePath/Blueberry.png'
    WHEN 25 THEN 'https://stardewvalleywiki.com/Special:FilePath/Starfruit.png'
    WHEN 26 THEN 'https://stardewvalleywiki.com/Special:FilePath/Corn.png'
    WHEN 27 THEN 'https://stardewvalleywiki.com/Special:FilePath/Bok_Choy.png'
    WHEN 28 THEN 'https://stardewvalleywiki.com/Special:FilePath/Eggplant.png'
    WHEN 29 THEN 'https://stardewvalleywiki.com/Special:FilePath/Beet.png'
    WHEN 30 THEN 'https://stardewvalleywiki.com/Special:FilePath/Amaranth.png'
    WHEN 31 THEN 'https://stardewvalleywiki.com/Special:FilePath/Cranberries.png'
    WHEN 32 THEN 'https://stardewvalleywiki.com/Special:FilePath/Artichoke.png'
    WHEN 33 THEN 'https://stardewvalleywiki.com/Special:FilePath/Broccoli.png'
    WHEN 34 THEN 'https://stardewvalleywiki.com/Special:FilePath/Grape.png'
    WHEN 35 THEN 'https://stardewvalleywiki.com/Special:FilePath/Yam.png'
    WHEN 36 THEN 'https://stardewvalleywiki.com/Special:FilePath/Fairy_Rose.png'
    WHEN 37 THEN 'https://stardewvalleywiki.com/Special:FilePath/Pumpkin.png'
    WHEN 38 THEN 'https://stardewvalleywiki.com/Special:FilePath/Powdermelon.png'
    WHEN 39 THEN 'https://stardewvalleywiki.com/Special:FilePath/Coffee_Bean.png'
    WHEN 40 THEN 'https://stardewvalleywiki.com/Special:FilePath/Cactus_Fruit.png'
    WHEN 41 THEN 'https://stardewvalleywiki.com/Special:FilePath/Pineapple.png'
    WHEN 42 THEN 'https://stardewvalleywiki.com/Special:FilePath/Ancient_Fruit.png'
    WHEN 43 THEN 'https://stardewvalleywiki.com/Special:FilePath/Sweet_Gem_Berry.png'
    WHEN 44 THEN 'https://stardewvalleywiki.com/Special:FilePath/Taro_Root.png'
    WHEN 45 THEN 'https://stardewvalleywiki.com/Special:FilePath/Qi_Fruit.png'
    WHEN 46 THEN 'https://stardewvalleywiki.com/Special:FilePath/Fiber.png'
END
WHERE crop_id BETWEEN 1 AND 46;
""")

conn.commit()

print("Imagens das plantações atualizadas!")

# Conferir registros
cursor.execute("""
SELECT crop_id, name, image_path
FROM Crops
ORDER BY crop_id
""")

for crop in cursor.fetchall():
    print(crop)

conn.close()
