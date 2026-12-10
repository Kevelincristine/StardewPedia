# Stardew Pedia

A cozy, searchable Stardew Valley encyclopedia built with Streamlit and the
project's existing SQLite database. The application opens the database in
read-only mode; it does not initialize, reset, or alter the database.

## Run locally (Windows)

From the project directory, create and activate a virtual environment, install
the application dependencies, and start Streamlit:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit (usually <http://localhost:8501>).

## Sections

- **Home:** database-backed collection counts and links to each encyclopedia.
- **Characters:** search and filter residents; inspect birthdays, gifts, and
  recorded relationships.
- **Gifts:** browse the gift catalog and query recorded character preferences.
- **Crops:** search by name or season and compare growth times.
- **Locations:** browse places, descriptions, and linked characters.
- **Seasons:** view the local season art alongside crops, birthdays, and events.
- **Events:** filter the festival listing by season and inspect event images.

Season artwork is stored in `img/`. Other image paths are loaded from their
database URLs when viewed; unavailable or missing images use a local,
generated fallback. The `Gifts` table has no image URLs, so gifts are shown
without invented artwork.
