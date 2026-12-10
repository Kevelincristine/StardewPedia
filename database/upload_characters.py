
import sqlite3

# Conectar ao banco de dados
conn = sqlite3.connect("stardew_pedia.db")
cursor = conn.cursor()

# Atualizar os links das imagens
cursor.execute("""
UPDATE Characters
SET image_path = CASE character_id
    WHEN 1 THEN 'https://stardewvalleywiki.com/Special:FilePath/Alex.png'
    WHEN 2 THEN 'https://stardewvalleywiki.com/Special:FilePath/Elliott.png'
    WHEN 3 THEN 'https://stardewvalleywiki.com/Special:FilePath/Harvey.png'
    WHEN 4 THEN 'https://stardewvalleywiki.com/Special:FilePath/Sam.png'
    WHEN 5 THEN 'https://stardewvalleywiki.com/Special:FilePath/Sebastian.png'
    WHEN 6 THEN 'https://stardewvalleywiki.com/Special:FilePath/Shane.png'
    WHEN 7 THEN 'https://stardewvalleywiki.com/Special:FilePath/Abigail.png'
    WHEN 8 THEN 'https://stardewvalleywiki.com/Special:FilePath/Emily.png'
    WHEN 9 THEN 'https://stardewvalleywiki.com/Special:FilePath/Haley.png'
    WHEN 10 THEN 'https://stardewvalleywiki.com/Special:FilePath/Leah.png'
    WHEN 11 THEN 'https://stardewvalleywiki.com/Special:FilePath/Maru.png'
    WHEN 12 THEN 'https://stardewvalleywiki.com/Special:FilePath/Penny.png'
    WHEN 13 THEN 'https://stardewvalleywiki.com/Special:FilePath/Dwarf.png'
    WHEN 14 THEN 'https://stardewvalleywiki.com/Special:FilePath/Caroline.png'
    WHEN 15 THEN 'https://stardewvalleywiki.com/Special:FilePath/Clint.png'
    WHEN 16 THEN 'https://stardewvalleywiki.com/Special:FilePath/Demetrius.png'
    WHEN 17 THEN 'https://stardewvalleywiki.com/Special:FilePath/Evelyn.png'
    WHEN 18 THEN 'https://stardewvalleywiki.com/Special:FilePath/Wizard.png'
    WHEN 19 THEN 'https://stardewvalleywiki.com/Special:FilePath/George.png'
    WHEN 20 THEN 'https://stardewvalleywiki.com/Special:FilePath/Gus.png'
    WHEN 21 THEN 'https://stardewvalleywiki.com/Special:FilePath/Jas.png'
    WHEN 22 THEN 'https://stardewvalleywiki.com/Special:FilePath/Jodi.png'
    WHEN 23 THEN 'https://stardewvalleywiki.com/Special:FilePath/Kent.png'
    WHEN 24 THEN 'https://stardewvalleywiki.com/Special:FilePath/Krobus.png'
    WHEN 25 THEN 'https://stardewvalleywiki.com/Special:FilePath/Leo.png'
    WHEN 26 THEN 'https://stardewvalleywiki.com/Special:FilePath/Lewis.png'
    WHEN 27 THEN 'https://stardewvalleywiki.com/Special:FilePath/Linus.png'
    WHEN 28 THEN 'https://stardewvalleywiki.com/Special:FilePath/Marnie.png'
    WHEN 29 THEN 'https://stardewvalleywiki.com/Special:FilePath/Pam.png'
    WHEN 30 THEN 'https://stardewvalleywiki.com/Special:FilePath/Pierre.png'
    WHEN 31 THEN 'https://stardewvalleywiki.com/Special:FilePath/Robin.png'
    WHEN 32 THEN 'https://stardewvalleywiki.com/Special:FilePath/Sandy.png'
    WHEN 33 THEN 'https://stardewvalleywiki.com/Special:FilePath/Vincent.png'
    WHEN 34 THEN 'https://stardewvalleywiki.com/Special:FilePath/Willy.png'
    WHEN 35 THEN 'https://stardewvalleywiki.com/Special:FilePath/Henchman.png'
    WHEN 36 THEN 'https://stardewvalleywiki.com/Special:FilePath/Grandpa.png'
    WHEN 37 THEN 'https://stardewvalleywiki.com/Special:FilePath/Fizz.png'
    WHEN 38 THEN 'https://stardewvalleywiki.com/Special:FilePath/Gil.png'
    WHEN 39 THEN 'https://stardewvalleywiki.com/Special:FilePath/Governor.png'
    WHEN 40 THEN 'https://stardewvalleywiki.com/Special:FilePath/Gunther.png'
    WHEN 41 THEN 'https://stardewvalleywiki.com/Special:FilePath/Marlon.png'
    WHEN 42 THEN 'https://stardewvalleywiki.com/Special:FilePath/Morris.png'
    WHEN 43 THEN 'https://stardewvalleywiki.com/Special:FilePath/Birdie.png'
    WHEN 44 THEN 'https://stardewvalleywiki.com/Special:FilePath/Professor_Snail.png'
    WHEN 45 THEN 'https://stardewvalleywiki.com/Special:FilePath/Bouncer.png'
    WHEN 46 THEN 'https://stardewvalleywiki.com/Special:FilePath/Mr._Qi.png'
    WHEN 47 THEN 'https://stardewvalleywiki.com/Special:FilePath/Old_Mariner.png'
END
WHERE character_id BETWEEN 1 AND 47;
""")

# Salvar alterações
conn.commit()

print("Links das imagens atualizados!")

# Fechar conexão
conn.close()
