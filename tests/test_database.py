import sqlite3
import unittest

from database import (
    DATABASE_PATH,
    get_character_gifts,
    get_character_relationships,
    get_characters,
    get_crops,
    get_events,
    get_gift_preferences,
    get_locations,
)


class DatabaseQueryTests(unittest.TestCase):
    def test_character_search_and_relationship_joins(self):
        characters = get_characters(search="abigail")
        self.assertEqual(len(characters), 1)
        self.assertEqual(characters[0]["birthday_season"], "Fall")
        self.assertIsNotNone(characters[0]["location"])

        gifts = get_character_gifts(characters[0]["character_id"], "loves")
        self.assertTrue(any(gift["gift"] == "Ametista" for gift in gifts))
        relationships = get_character_relationships(characters[0]["character_id"])
        self.assertTrue(
            any(row["related_character"] == "Caroline" for row in relationships)
        )

    def test_gift_preference_filter_and_search(self):
        preferences = get_gift_preferences(7, "loves", "Ametista")
        self.assertEqual(
            [(row["gift"], row["preference_type"]) for row in preferences],
            [("Ametista", "loves")],
        )
        self.assertEqual(get_gift_preferences(7, "hates", "not a real gift"), [])

    def test_crop_and_event_season_joins(self):
        crops = get_crops(search="Morango", season="Spring")
        self.assertEqual(len(crops), 1)
        self.assertEqual(crops[0]["seasons"], "Spring")

        summer_events = get_events("Summer")
        self.assertGreater(len(summer_events), 0)
        self.assertTrue(all(event["season"] == "Summer" for event in summer_events))

    def test_location_search_and_database_is_read_only(self):
        locations = get_locations("Fazenda")
        self.assertTrue(any("Fazenda" in row["name"] for row in locations))

        connection = sqlite3.connect(
            DATABASE_PATH.as_uri() + "?mode=ro",
            uri=True,
        )
        try:
            with self.assertRaises(sqlite3.OperationalError):
                connection.execute("CREATE TABLE app_test_write (value TEXT)")
        finally:
            connection.close()


if __name__ == "__main__":
    unittest.main()
