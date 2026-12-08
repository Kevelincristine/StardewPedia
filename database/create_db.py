from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "stardew_pedia.db"

SQL_FILES = [
    "schema.sql",
    "seasons.sql",
    "locations.sql",
    "characters.sql",
    "Gifts.sql",
    "Gift_preferences.sql",
    "relationships.sql",
    "events.sql",
    "crops.sql",
    "crop_seasons.sql",
    "test.sql"
]

connection = sqlite3.connect(DB_PATH)
try:
    connection.execute("PRAGMA foreign_keys = ON")

    for filename in SQL_FILES:
        sql_path = BASE_DIR / filename
        with sql_path.open("r", encoding="utf-8") as file:
            connection.executescript(file.read())

    connection.commit()
finally:
    connection.close()

print("Stardew Pedia: banco criado e dados inseridos com sucesso!")