"""Read-only queries for the Stardew Pedia SQLite database."""

from contextlib import contextmanager
from pathlib import Path
import sqlite3


PROJECT_ROOT = Path(__file__).resolve().parent
DATABASE_PATH = PROJECT_ROOT / "database" / "stardew_pedia.db"


@contextmanager
def get_connection():
    """Open and close a read-only connection to the existing project database."""
    if not DATABASE_PATH.is_file():
        raise FileNotFoundError(f"Stardew Pedia database not found: {DATABASE_PATH}")

    connection = sqlite3.connect(
        DATABASE_PATH.as_uri() + "?mode=ro",
        uri=True,
        timeout=5,
    )
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        yield connection
    finally:
        connection.close()


def _query(sql, parameters=()):
    with get_connection() as connection:
        return [dict(row) for row in connection.execute(sql, parameters).fetchall()]


def get_counts():
    row = _query(
        """
        SELECT
            (SELECT COUNT(*) FROM Characters) AS characters,
            (SELECT COUNT(*) FROM Crops) AS crops,
            (SELECT COUNT(*) FROM Locations) AS locations,
            (SELECT COUNT(*) FROM Events) AS events,
            (SELECT COUNT(*) FROM Gifts) AS gifts
        """
    )[0]
    return row


def get_seasons():
    return _query(
        """
        SELECT season_id, name, image_path
        FROM Seasons
        ORDER BY season_id
        """
    )


def get_characters(search="", season="", location="", marriageable=None):
    conditions = []
    parameters = []

    if search:
        conditions.append("c.name LIKE ? COLLATE NOCASE")
        parameters.append(f"%{search}%")
    if season:
        conditions.append("s.name = ?")
        parameters.append(season)
    if location:
        conditions.append("l.name = ?")
        parameters.append(location)
    if marriageable is not None:
        conditions.append("c.marriageable = ?")
        parameters.append(int(marriageable))

    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    return _query(
        f"""
        SELECT
            c.character_id,
            c.name,
            c.description,
            c.birthday_day,
            s.name AS birthday_season,
            l.name AS location,
            c.marriageable,
            c.image_path
        FROM Characters c
        LEFT JOIN Seasons s ON s.season_id = c.birthday_season_id
        LEFT JOIN Locations l ON l.location_id = c.location_id
        {where}
        ORDER BY c.name COLLATE NOCASE
        """,
        parameters,
    )


def get_character_gifts(character_id, preference_type=""):
    conditions = ["gp.character_id = ?"]
    parameters = [character_id]
    if preference_type:
        conditions.append("gp.preference_type = ?")
        parameters.append(preference_type)
    return _query(
        f"""
        SELECT g.gift_id, g.name AS gift, gp.preference_type
        FROM Gift_Preferences gp
        JOIN Gifts g ON g.gift_id = gp.gift_id
        WHERE {' AND '.join(conditions)}
        ORDER BY
            CASE gp.preference_type
                WHEN 'loves' THEN 1
                WHEN 'likes' THEN 2
                WHEN 'dislikes' THEN 3
                WHEN 'hates' THEN 4
            END,
            g.name COLLATE NOCASE
        """,
        parameters,
    )


def get_character_relationships(character_id):
    return _query(
        """
        SELECT
            CASE
                WHEN r.character_id_1 = ? THEN c2.name
                ELSE c1.name
            END AS related_character,
            r.relationship_type
        FROM Relationships r
        JOIN Characters c1 ON c1.character_id = r.character_id_1
        JOIN Characters c2 ON c2.character_id = r.character_id_2
        WHERE r.character_id_1 = ? OR r.character_id_2 = ?
        ORDER BY related_character COLLATE NOCASE
        """,
        (character_id, character_id, character_id),
    )


def get_gifts(search=""):
    conditions = []
    parameters = []
    if search:
        conditions.append("g.name LIKE ? COLLATE NOCASE")
        parameters.append(f"%{search}%")
    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    return _query(
        f"""
        SELECT g.gift_id, g.name, g.image_path
        FROM Gifts g
        {where}
        ORDER BY g.name COLLATE NOCASE
        """,
        parameters,
    )


def get_gift_preferences(character_id, preference_type="", search=""):
    conditions = ["gp.character_id = ?"]
    parameters = [character_id]
    if preference_type:
        conditions.append("gp.preference_type = ?")
        parameters.append(preference_type)
    if search:
        conditions.append("g.name LIKE ? COLLATE NOCASE")
        parameters.append(f"%{search}%")
    return _query(
        f"""
        SELECT g.gift_id, g.name AS gift, gp.preference_type
        FROM Gift_Preferences gp
        JOIN Gifts g ON g.gift_id = gp.gift_id
        WHERE {' AND '.join(conditions)}
        ORDER BY
            CASE gp.preference_type
                WHEN 'loves' THEN 1
                WHEN 'likes' THEN 2
                WHEN 'dislikes' THEN 3
                WHEN 'hates' THEN 4
            END,
            g.name COLLATE NOCASE
        """,
        parameters,
    )


def get_gift_preferences_for_gift(gift_id):
    return _query(
        """
        SELECT c.name AS character, gp.preference_type
        FROM Gift_Preferences gp
        JOIN Characters c ON c.character_id = gp.character_id
        WHERE gp.gift_id = ?
        ORDER BY
            CASE gp.preference_type
                WHEN 'loves' THEN 1
                WHEN 'likes' THEN 2
                WHEN 'dislikes' THEN 3
                WHEN 'hates' THEN 4
            END,
            c.name COLLATE NOCASE
        """,
        (gift_id,),
    )


def get_crops(search="", season=""):
    conditions = []
    parameters = []
    if search:
        conditions.append("c.name LIKE ? COLLATE NOCASE")
        parameters.append(f"%{search}%")
    if season:
        conditions.append(
            """
            EXISTS (
                SELECT 1
                FROM Crop_Seasons cs_filter
                JOIN Seasons s_filter ON s_filter.season_id = cs_filter.season_id
                WHERE cs_filter.crop_id = c.crop_id AND s_filter.name = ?
            )
            """
        )
        parameters.append(season)
    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    return _query(
        f"""
        SELECT
            c.crop_id,
            c.name,
            c.growth_days,
            c.image_path,
            GROUP_CONCAT(s.name, ', ') AS seasons
        FROM Crops c
        LEFT JOIN Crop_Seasons cs ON cs.crop_id = c.crop_id
        LEFT JOIN Seasons s ON s.season_id = cs.season_id
        {where}
        GROUP BY c.crop_id
        ORDER BY c.name COLLATE NOCASE
        """,
        parameters,
    )


def get_locations(search=""):
    conditions = []
    parameters = []
    if search:
        conditions.append("l.name LIKE ? COLLATE NOCASE")
        parameters.append(f"%{search}%")
    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    return _query(
        f"""
        SELECT l.location_id, l.name, l.description, l.image_path
        FROM Locations l
        {where}
        ORDER BY l.name COLLATE NOCASE
        """,
        parameters,
    )


def get_location_characters(location_id):
    return _query(
        """
        SELECT name
        FROM Characters
        WHERE location_id = ?
        ORDER BY name COLLATE NOCASE
        """,
        (location_id,),
    )


def get_events(season=""):
    conditions = []
    parameters = []
    if season:
        conditions.append("s.name = ?")
        parameters.append(season)
    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    return _query(
        f"""
        SELECT
            e.event_id,
            e.name,
            s.name AS season,
            e.day_of_season,
            e.image_path
        FROM Events e
        JOIN Seasons s ON s.season_id = e.season_id
        {where}
        ORDER BY s.season_id, e.day_of_season, e.name COLLATE NOCASE
        """,
        parameters,
    )
