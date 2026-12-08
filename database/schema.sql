
-- Stardew Pedia schema.sql
-- Database: SQLite
-- Purpose: Create the relational structure defined in the ERD.
-- All table and column names use double quotes.

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

CREATE TABLE IF NOT EXISTS "Locations" (
    "location_id" INTEGER PRIMARY KEY,
    "name" TEXT NOT NULL UNIQUE,
    "description" TEXT,
    "image_path" TEXT
);

CREATE TABLE IF NOT EXISTS "Seasons" (
    "season_id" INTEGER PRIMARY KEY,
    "name" TEXT NOT NULL UNIQUE
        CHECK ("name" IN ('Spring', 'Summer', 'Fall', 'Winter')),
    "image_path" TEXT
);

CREATE TABLE IF NOT EXISTS "Characters" (
    "character_id" INTEGER PRIMARY KEY,
    "name" TEXT NOT NULL UNIQUE,
    "description" TEXT NOT NULL,
    "birthday_season_id" INTEGER,
    "birthday_day" INTEGER,
    "location_id" INTEGER,
    "marriageable" INTEGER NOT NULL
        CHECK ("marriageable" IN (0, 1)),
    "image_path" TEXT,

    CONSTRAINT "fk_characters_birthday_season"
        FOREIGN KEY ("birthday_season_id")
        REFERENCES "Seasons" ("season_id")
        ON UPDATE CASCADE
        ON DELETE RESTRICT,

    CONSTRAINT "fk_characters_location"
        FOREIGN KEY ("location_id")
        REFERENCES "Locations" ("location_id")
        ON UPDATE CASCADE
        ON DELETE SET NULL,

    CONSTRAINT "chk_characters_birthday_pair"
        CHECK (
            ("birthday_season_id" IS NULL AND "birthday_day" IS NULL)
            OR
            ("birthday_season_id" IS NOT NULL AND "birthday_day" IS NOT NULL)
        ),

    CONSTRAINT "chk_characters_birthday_day"
        CHECK ("birthday_day" IS NULL OR "birthday_day" BETWEEN 1 AND 28)
);

CREATE TABLE IF NOT EXISTS "Gifts" (
    "gift_id" INTEGER PRIMARY KEY,
    "name" TEXT NOT NULL UNIQUE,
    "image_path" TEXT
);

CREATE TABLE IF NOT EXISTS "Gift_Preferences" (
    "character_id" INTEGER NOT NULL,
    "gift_id" INTEGER NOT NULL,
    "preference_type" TEXT NOT NULL
        CHECK (
            "preference_type" IN ('loves', 'likes', 'dislikes', 'hates')
        ),

    PRIMARY KEY ("character_id", "gift_id"),

    CONSTRAINT "fk_gift_preferences_character"
        FOREIGN KEY ("character_id")
        REFERENCES "Characters" ("character_id")
        ON UPDATE CASCADE
        ON DELETE CASCADE,

    CONSTRAINT "fk_gift_preferences_gift"
        FOREIGN KEY ("gift_id")
        REFERENCES "Gifts" ("gift_id")
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS "Relationships" (
    "relationship_id" INTEGER PRIMARY KEY,
    "character_id_1" INTEGER NOT NULL,
    "character_id_2" INTEGER NOT NULL,
    "relationship_type" TEXT NOT NULL,

    CONSTRAINT "fk_relationships_character_1"
        FOREIGN KEY ("character_id_1")
        REFERENCES "Characters" ("character_id")
        ON UPDATE CASCADE
        ON DELETE CASCADE,

    CONSTRAINT "fk_relationships_character_2"
        FOREIGN KEY ("character_id_2")
        REFERENCES "Characters" ("character_id")
        ON UPDATE CASCADE
        ON DELETE CASCADE,

    CONSTRAINT "chk_relationships_distinct_characters"
        CHECK ("character_id_1" < "character_id_2"),

    CONSTRAINT "uq_relationships_pair_type"
        UNIQUE ("character_id_1", "character_id_2", "relationship_type")
);

CREATE TABLE IF NOT EXISTS "Events" (
    "event_id" INTEGER PRIMARY KEY,
    "name" TEXT NOT NULL,
    "season_id" INTEGER NOT NULL,
    "day_of_season" INTEGER NOT NULL
        CHECK ("day_of_season" BETWEEN 1 AND 28),
    "image_path" TEXT,

    CONSTRAINT "fk_events_season"
        FOREIGN KEY ("season_id")
        REFERENCES "Seasons" ("season_id")
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS "Crops" (
    "crop_id" INTEGER PRIMARY KEY,
    "name" TEXT NOT NULL UNIQUE,
    "growth_days" INTEGER NOT NULL
        CHECK ("growth_days" > 0),
    "image_path" TEXT
);

CREATE TABLE IF NOT EXISTS "Crop_Seasons" (
    "crop_id" INTEGER NOT NULL,
    "season_id" INTEGER NOT NULL,

    PRIMARY KEY ("crop_id", "season_id"),

    CONSTRAINT "fk_crop_seasons_crop"
        FOREIGN KEY ("crop_id")
        REFERENCES "Crops" ("crop_id")
        ON UPDATE CASCADE
        ON DELETE CASCADE,

    CONSTRAINT "fk_crop_seasons_season"
        FOREIGN KEY ("season_id")
        REFERENCES "Seasons" ("season_id")
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS "idx_characters_birthday_season"
    ON "Characters" ("birthday_season_id");

CREATE INDEX IF NOT EXISTS "idx_characters_location"
    ON "Characters" ("location_id");

CREATE INDEX IF NOT EXISTS "idx_gift_preferences_gift"
    ON "Gift_Preferences" ("gift_id");

CREATE INDEX IF NOT EXISTS "idx_relationships_character_2"
    ON "Relationships" ("character_id_2");

CREATE INDEX IF NOT EXISTS "idx_events_season"
    ON "Events" ("season_id");

CREATE INDEX IF NOT EXISTS "idx_crop_seasons_season"
    ON "Crop_Seasons" ("season_id");

COMMIT;

-- End of Stardew Pedia schema.
