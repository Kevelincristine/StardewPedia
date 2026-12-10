
import sqlite3

connection = sqlite3.connect("stardew_pedia.db")
cursor = connection.cursor()

print("\n===== TESTE 1: CHAVES ESTRANGEIRAS =====")

cursor.execute("PRAGMA foreign_key_check")
print(cursor.fetchall())

print("\n===== TESTE 2: PREFERÊNCIAS POR PERSONAGEM =====")

cursor.execute("""
    SELECT
        c.name,
        COUNT(gp.gift_id) AS total
    FROM Characters c
    LEFT JOIN Gift_Preferences gp
        ON c.character_id = gp.character_id
    GROUP BY c.character_id
    ORDER BY total DESC;
""")

for row in cursor.fetchall():
    print(row)

print("\n===== TESTE 3: DUPLICIDADES =====")

cursor.execute("""
    SELECT character_id, gift_id, COUNT(*)
    FROM Gift_Preferences
    GROUP BY character_id, gift_id
    HAVING COUNT(*) > 1;
""")

print("Duplicidades:", cursor.fetchall())

print("\n===== TESTE 4: PREFERÊNCIAS INVÁLIDAS =====")

cursor.execute("""
    SELECT *
    FROM Gift_Preferences
    WHERE preference_type NOT IN ('loves', 'likes', 'hates');
""")

print("Preferências inválidas:", cursor.fetchall())


print("\n===== TESTE 5: PRESENTES MAIS AMADOS =====")

cursor.execute("""
    SELECT
        g.name,
        COUNT(*) AS total
    FROM Gifts g
    JOIN Gift_Preferences gp
        ON g.gift_id = gp.gift_id
    WHERE gp.preference_type = 'loves'
    GROUP BY g.gift_id, g.name
    ORDER BY total DESC, g.name
    LIMIT 10;
""")

for row in cursor.fetchall():
    print(row)


print("\n===== TESTE 6: COBERTURA DAS PREFERÊNCIAS =====")

cursor.execute("""
    SELECT
        COUNT(DISTINCT c.character_id) AS total_personagens,
        COUNT(DISTINCT gp.character_id) AS personagens_com_preferencias
    FROM Characters c
    LEFT JOIN Gift_Preferences gp
        ON c.character_id = gp.character_id;
""")

total, com_preferencias = cursor.fetchone()

print("Total de personagens:", total)
print("Com preferências:", com_preferencias)
print("Sem preferências:", total - com_preferencias)

if total:
    print("Cobertura:", f"{com_preferencias / total * 100:.2f}%")

print(cursor.fetchall())

for row in cursor.fetchall():
    print(row)

connection.close()

print("\nVerificação finalizada!")
