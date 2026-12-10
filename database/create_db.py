
import sqlite3
import sys
from pathlib import Path
from collections import Counter


# ============================================================
# STARDew PEDIA - DATABASE TEST SUITE
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "stardew_pedia.db"

EXPECTED_TABLES = {
    "Locations",
    "Seasons",
    "Characters",
    "Gifts",
    "Gift_Preferences",
    "Relationships",
    "Events",
    "Crops",
    "Crop_Seasons"
}

EXPECTED_INDEXES = {
    "idx_characters_birthday_season",
    "idx_characters_location",
    "idx_gift_preferences_gift",
    "idx_relationships_character_2",
    "idx_events_season",
    "idx_crop_seasons_season"
}

VALID_PREFERENCES = {
    "loves",
    "likes",
    "dislikes",
    "hates"
}

VALID_SEASONS = {
    "Spring",
    "Summer",
    "Fall",
    "Winter"
}


# ============================================================
# TEST RUNNER
# ============================================================

results = []


def run_test(category, name, test_function):
    try:
        passed, details = test_function()

        results.append({
            "category": category,
            "name": name,
            "passed": bool(passed),
            "details": str(details)
        })

    except Exception as error:
        results.append({
            "category": category,
            "name": name,
            "passed": False,
            "details": f"Unexpected error: {error}"
        })


def no_rows(connection, query):
    rows = connection.execute(query).fetchall()

    return len(rows) == 0, (
        "No problems found."
        if not rows
        else f"{len(rows)} problematic record(s): {rows[:10]}"
    )


def check_value(connection, query, expected):
    result = connection.execute(query).fetchone()[0]

    return result == expected, (
        f"Expected: {expected} | Found: {result}"
    )


# ============================================================
# 1. DATABASE INTEGRITY
# ============================================================

def test_integrity(connection):
    result = connection.execute(
        "PRAGMA integrity_check"
    ).fetchall()

    messages = [row[0] for row in result]

    return messages == ["ok"], messages


def test_foreign_keys(connection):
    rows = connection.execute(
        "PRAGMA foreign_key_check"
    ).fetchall()

    return len(rows) == 0, (
        "No foreign key violations."
        if not rows
        else f"Violations: {rows[:10]}"
    )


def test_foreign_keys_enabled(connection):
    enabled = connection.execute(
        "PRAGMA foreign_keys"
    ).fetchone()[0]

    return enabled == 1, f"Foreign keys enabled: {enabled}"


# ============================================================
# 2. DATABASE STRUCTURE
# ============================================================

def test_tables(connection):
    tables = {
        row[0]
        for row in connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
        """)
    }

    missing = EXPECTED_TABLES - tables
    unexpected = tables - EXPECTED_TABLES

    return len(missing) == 0, (
        f"Missing: {missing or 'None'} | "
        f"Unexpected: {unexpected or 'None'}"
    )


def test_indexes(connection):
    indexes = {
        row[0]
        for row in connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'index'
            AND sql IS NOT NULL
        """)
    }

    missing = EXPECTED_INDEXES - indexes

    return len(missing) == 0, (
        f"Missing indexes: {missing or 'None'}"
    )


def test_primary_keys(connection):
    tables = sorted(EXPECTED_TABLES)
    problems = []

    for table in tables:
        columns = connection.execute(
            f'PRAGMA table_info("{table}")'
        ).fetchall()

        primary_keys = [
            column[1] for column in columns if column[5] > 0
        ]

        if not primary_keys:
            problems.append(f"{table}: no primary key")

    return len(problems) == 0, problems or "All tables have primary keys."


def test_required_fields(connection):
    problems = []

    for table in sorted(EXPECTED_TABLES):
        columns = connection.execute(
            f'PRAGMA table_info("{table}")'
        ).fetchall()

        for column in columns:
            column_name = column[1]
            is_required = column[3] == 1 or column[5] > 0

            if not is_required:
                continue

            count = connection.execute(
                f'SELECT COUNT(*) FROM "{table}" '
                f'WHERE "{column_name}" IS NULL'
            ).fetchone()[0]

            if count:
                problems.append(
                    f"{table}.{column_name}: {count} NULL value(s)"
                )

    return len(problems) == 0, problems or "No missing required values."


# ============================================================
# 3. DUPLICATE RECORDS
# ============================================================

def test_duplicate_characters(connection):
    return no_rows(connection, """
        SELECT name, COUNT(*)
        FROM Characters
        GROUP BY name
        HAVING COUNT(*) > 1
    """)


def test_duplicate_gifts(connection):
    return no_rows(connection, """
        SELECT name, COUNT(*)
        FROM Gifts
        GROUP BY name
        HAVING COUNT(*) > 1
    """)


def test_duplicate_preferences(connection):
    return no_rows(connection, """
        SELECT character_id, gift_id, COUNT(*)
        FROM Gift_Preferences
        GROUP BY character_id, gift_id
        HAVING COUNT(*) > 1
    """)


def test_duplicate_crop_seasons(connection):
    return no_rows(connection, """
        SELECT crop_id, season_id, COUNT(*)
        FROM Crop_Seasons
        GROUP BY crop_id, season_id
        HAVING COUNT(*) > 1
    """)


def test_duplicate_relationships(connection):
    return no_rows(connection, """
        SELECT
            character_id_1,
            character_id_2,
            relationship_type,
            COUNT(*)
        FROM Relationships
        GROUP BY
            character_id_1,
            character_id_2,
            relationship_type
        HAVING COUNT(*) > 1
    """)


# ============================================================
# 4. BUSINESS RULE VALIDATION
# ============================================================

def test_invalid_preferences(connection):
    return no_rows(connection, """
        SELECT *
        FROM Gift_Preferences
        WHERE preference_type NOT IN (
            'loves', 'likes', 'dislikes', 'hates'
        )
    """)


def test_invalid_seasons(connection):
    return no_rows(connection, """
        SELECT *
        FROM Seasons
        WHERE name NOT IN (
            'Spring', 'Summer', 'Fall', 'Winter'
        )
    """)


def test_invalid_birthdays(connection):
    return no_rows(connection, """
        SELECT *
        FROM Characters
        WHERE birthday_day IS NOT NULL
        AND birthday_day NOT BETWEEN 1 AND 28
    """)


def test_birthday_pair(connection):
    return no_rows(connection, """
        SELECT *
        FROM Characters
        WHERE
            (birthday_season_id IS NULL AND birthday_day IS NOT NULL)
            OR
            (birthday_season_id IS NOT NULL AND birthday_day IS NULL)
    """)


def test_invalid_crop_growth(connection):
    return no_rows(connection, """
        SELECT *
        FROM Crops
        WHERE growth_days <= 0
    """)


def test_invalid_event_days(connection):
    return no_rows(connection, """
        SELECT *
        FROM Events
        WHERE day_of_season NOT BETWEEN 1 AND 28
    """)


def test_invalid_relationship_pairs(connection):
    return no_rows(connection, """
        SELECT *
        FROM Relationships
        WHERE character_id_1 >= character_id_2
    """)


# ============================================================
# 5. RELATIONSHIP VALIDATION
# ============================================================

def test_characters_without_preferences(connection):
    return no_rows(connection, """
        SELECT c.character_id, c.name
        FROM Characters c
        WHERE NOT EXISTS (
            SELECT 1
            FROM Gift_Preferences gp
            WHERE gp.character_id = c.character_id
        )
    """)


def test_gifts_without_preferences(connection):
    return no_rows(connection, """
        SELECT g.gift_id, g.name
        FROM Gifts g
        WHERE NOT EXISTS (
            SELECT 1
            FROM Gift_Preferences gp
            WHERE gp.gift_id = g.gift_id
        )
    """)


def test_crops_without_seasons(connection):
    return no_rows(connection, """
        SELECT c.crop_id, c.name
        FROM Crops c
        WHERE NOT EXISTS (
            SELECT 1
            FROM Crop_Seasons cs
            WHERE cs.crop_id = c.crop_id
        )
    """)


# ============================================================
# 6. DATA COVERAGE REPORT
# ============================================================

def show_coverage(connection):
    print("\n" + "=" * 60)
    print("DATA COVERAGE REPORT")
    print("=" * 60)

    queries = {
        "Characters": "SELECT COUNT(*) FROM Characters",
        "Gifts": "SELECT COUNT(*) FROM Gifts",
        "Gift preferences": "SELECT COUNT(*) FROM Gift_Preferences",
        "Locations": "SELECT COUNT(*) FROM Locations",
        "Relationships": "SELECT COUNT(*) FROM Relationships",
        "Events": "SELECT COUNT(*) FROM Events",
        "Crops": "SELECT COUNT(*) FROM Crops",
        "Crop seasons": "SELECT COUNT(*) FROM Crop_Seasons",
        "Seasons": "SELECT COUNT(*) FROM Seasons"
    }

    for label, query in queries.items():
        total = connection.execute(query).fetchone()[0]
        print(f"{label:<25} {total:>8}")

    print("\nPreferences by type:")

    rows = connection.execute("""
        SELECT preference_type, COUNT(*)
        FROM Gift_Preferences
        GROUP BY preference_type
        ORDER BY preference_type
    """).fetchall()

    for preference, total in rows:
        print(f"{preference:<25} {total:>8}")

    print("\nCrops by season:")

    rows = connection.execute("""
        SELECT s.name, COUNT(cs.crop_id)
        FROM Seasons s
        LEFT JOIN Crop_Seasons cs
            ON s.season_id = cs.season_id
        GROUP BY s.season_id, s.name
        ORDER BY s.season_id
    """).fetchall()

    for season, total in rows:
        print(f"{season:<25} {total:>8}")


# ============================================================
# 7. QUERY PERFORMANCE
# ============================================================

def show_query_plans(connection):
    print("\n" + "=" * 60)
    print("QUERY EXECUTION PLANS")
    print("=" * 60)

    queries = {
        "Gift search by character": """
            SELECT gift_id
            FROM Gift_Preferences
            WHERE character_id = 1
        """,

        "Gift search by gift": """
            SELECT character_id
            FROM Gift_Preferences
            WHERE gift_id = 76
        """,

        "Events by season": """
            SELECT *
            FROM Events
            WHERE season_id = 1
        """,

        "Crops by season": """
            SELECT crop_id
            FROM Crop_Seasons
            WHERE season_id = 1
        """
    }

    for label, query in queries.items():
        print(f"\n{label}:")

        plan = connection.execute(
            "EXPLAIN QUERY PLAN " + query
        ).fetchall()

        for row in plan:
            print(" ", row[3])


# ============================================================
# 8. TEST EXECUTION
# ============================================================

def main():

    if not DB_PATH.exists():
        print(f"ERROR: Database not found: {DB_PATH}")
        sys.exit(1)

    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    print("\n" + "=" * 60)
    print("STARDew PEDIA - DATABASE TEST SUITE")
    print("=" * 60)

    try:

        # 1. Database integrity
        run_test("Integrity", "SQLite integrity", 
                 lambda: test_integrity(connection))

        run_test("Integrity", "Foreign key check",
                 lambda: test_foreign_keys(connection))

        run_test("Integrity", "Foreign keys enabled",
                 lambda: test_foreign_keys_enabled(connection))

        # 2. Structure
        run_test("Structure", "Expected tables",
                 lambda: test_tables(connection))

        run_test("Structure", "Expected indexes",
                 lambda: test_indexes(connection))

        run_test("Structure", "Primary keys",
                 lambda: test_primary_keys(connection))

        run_test("Structure", "Required fields",
                 lambda: test_required_fields(connection))

        # 3. Duplicates
        run_test("Duplicates", "Duplicate characters",
                 lambda: test_duplicate_characters(connection))

        run_test("Duplicates", "Duplicate gifts",
                 lambda: test_duplicate_gifts(connection))

        run_test("Duplicates", "Duplicate preferences",
                 lambda: test_duplicate_preferences(connection))

        run_test("Duplicates", "Duplicate crop seasons",
                 lambda: test_duplicate_crop_seasons(connection))

        run_test("Duplicates", "Duplicate relationships",
                 lambda: test_duplicate_relationships(connection))

        # 4. Business rules
        run_test("Business rules", "Valid preferences",
                 lambda: test_invalid_preferences(connection))

        run_test("Business rules", "Valid seasons",
                 lambda: test_invalid_seasons(connection))

        run_test("Business rules", "Valid birthdays",
                 lambda: test_invalid_birthdays(connection))

        run_test("Business rules", "Birthday consistency",
                 lambda: test_birthday_pair(connection))

        run_test("Business rules", "Valid crop growth",
                 lambda: test_invalid_crop_growth(connection))

        run_test("Business rules", "Valid event days",
                 lambda: test_invalid_event_days(connection))

        run_test("Business rules", "Valid relationship pairs",
                 lambda: test_invalid_relationship_pairs(connection))

        # 5. Relationships / coverage
        run_test("Coverage", "Characters without preferences",
                 lambda: test_characters_without_preferences(connection))

        run_test("Coverage", "Gifts without preferences",
                 lambda: test_gifts_without_preferences(connection))

        run_test("Coverage", "Crops without seasons",
                 lambda: test_crops_without_seasons(connection))

        # Reports
        print("\n" + "=" * 60)
        print("AUTOMATED TEST RESULTS")
        print("=" * 60)

        for result in results:
            status = "PASS" if result["passed"] else "FAIL"

            print(
                f"[{status}] "
                f"[{result['category']}] "
                f"{result['name']}"
            )

            if not result["passed"]:
                print(f"       Details: {result['details']}")

        passed = sum(r["passed"] for r in results)
        failed = len(results) - passed

        print("\n" + "=" * 60)
        print("FINAL SUMMARY")
        print("=" * 60)

        print(f"Total tests: {len(results)}")
        print(f"Passed:      {passed}")
        print(f"Failed:      {failed}")

        if failed == 0:
            print("\nALL TESTS PASSED!")
        else:
            print("\nSOME TESTS FAILED. REVIEW THE DETAILS.")

        # Informational reports are not pass/fail tests.
        show_coverage(connection)
        show_query_plans(connection)

        sys.exit(1 if failed else 0)

    finally:
        connection.close()


if __name__ == "__main__":
    main()
