# Stardew Pedia - Design

## Purpose

Stardew Pedia helps Stardew Valley players find game-related information more easily, improving their gameplay experience and allowing them to enjoy the game in the long term without having to memorize small details.

The database consists of nine tables: `Characters`, `Crop_Seasons`, `Crops`, `Events`, `Gift_Preferences`, `Gifts`, `Locations`, `Relationships`, and `Seasons`. Each table is designed to store specific information that players may need during gameplay.

The target audience is primarily beginner Stardew Valley players who want to make the most of the game without having to memorize numerous details.

A relational database was chosen because it allows different tables containing distinct types of information to be connected. This structure increases the possibilities for data retrieval and makes the database more useful, organized, and efficient.

## Scope

Stardew Pedia was designed to focus on the most frequently searched information and details that players may find difficult to remember during gameplay, rather than attempting to cover every aspect of Stardew Valley.

The database includes information about characters, gift preferences, gifts, relationships, locations, crops, seasons, and events. These categories were selected to provide players with quick access to useful information and make common in-game decisions easier.

The database also includes image URLs to help users visually identify information across most of its tables. However, due to the large number of gifts and the amount of image data required, image URLs were not implemented in the `Gifts` table.

The project is intended to serve as a reference database for players, focusing on information retrieval rather than reproducing the game's mechanics or tracking individual player progress.

The project now includes a Python-based search interface using Streamlit, allowing users to explore the existing database through a graphical encyclopedia as well as SQL queries. Season artwork remains local, other entity images use their stored URLs, and gifts remain text-only because the `Gifts` table has no image URLs.


## Entities
The database consists of nine entities, each responsible for storing a specific category of information related to Stardew Valley. The tables are structured using primary keys, foreign keys, and integrity constraints to maintain consistency and establish relationships between the stored data.

1. Characters

Stores information about the characters in Stardew Valley.

character_id: INTEGER, primary key that uniquely identifies each character.

name: TEXT, required and unique character name.

description: TEXT, character description.

birthday_season_id: INTEGER, foreign key referencing Seasons.

birthday_day: INTEGER, character's birthday, restricted to values between 1 and 28.

location_id: INTEGER, foreign key referencing Locations.

marriageable: INTEGER, indicates whether a character is marriageable (0 or 1).

image_path: TEXT, URL or path used to reference the character's image.

Birthday information is subject to CHECK constraints, ensuring that the season and day are either both provided or both NULL.

2. Seasons

Stores the four seasons of the game: Spring, Summer, Fall, and Winter.

season_id: INTEGER, primary key.

name: TEXT, required and unique season name, restricted to the four valid seasons.

image_path: TEXT, URL or path referencing the season's image.

3. Locations

Stores information about the different locations available in the game.

location_id: INTEGER, primary key.

name: TEXT, required and unique location name.

description: TEXT, additional information about the location.

image_path: TEXT, URL or path referencing the location's image.

4. Gifts

Stores the gifts that can be given to characters.

gift_id: INTEGER, primary key.

name: TEXT, required and unique gift name.

image_path: TEXT, optional URL or path referencing the gift's image.

5. Gift_Preferences

Associative entity that connects characters to gifts and stores each character's preference for a particular gift.

character_id: INTEGER, foreign key referencing Characters.

gift_id: INTEGER, foreign key referencing Gifts.

preference_type: TEXT, indicates the character's reaction to the gift. Allowed values are loves, likes, dislikes, and hates.

The table uses a composite primary key (character_id, gift_id) to prevent duplicate associations between the same character and gift.

6. Relationships

Stores relationship information between pairs of characters.

relationship_id: INTEGER, primary key.

character_id_1: INTEGER, foreign key referencing Characters.

character_id_2: INTEGER, foreign key referencing Characters.

relationship_type: TEXT, describes the type of relationship between the two characters.

A CHECK constraint ensures that the first character ID is always smaller than the second, preventing reversed duplicate pairs. A UNIQUE constraint also prevents the same pair from having the same relationship type more than once.

7. Events

Stores information about in-game events and their dates.

event_id: INTEGER, primary key.

name: TEXT, required event name.

season_id: INTEGER, foreign key referencing Seasons.

day_of_season: INTEGER, required event day, restricted to values between 1 and 28.

image_path: TEXT, URL or path referencing the event's image.

8. Crops

Stores information about crops available in the game.

crop_id: INTEGER, primary key.

name: TEXT, required and unique crop name.

growth_days: INTEGER, number of days required for the crop to grow, restricted to positive values.

image_path: TEXT, URL or path referencing the crop's image.

9. Crop_Seasons

Associative entity that connects crops to the seasons in which they can be grown.

crop_id: INTEGER, foreign key referencing Crops.

season_id: INTEGER, foreign key referencing Seasons.

The table uses a composite primary key (crop_id, season_id) to prevent duplicate associations between the same crop and season.
## Relationships

The database uses primary keys and foreign keys to establish relationships between its nine tables. These relationships reduce data duplication and allow information from different entities to be combined through SQL queries.

1. Locations and Characters (One-to-Many)

A location can be associated with multiple characters, while each character can have one location.

Characters.location_id references Locations.location_id.

The relationship is one-to-many (1:N).

The location_id field in Characters is optional, allowing a character to have no assigned location.

If a location is deleted, the character record is preserved and its location_id is set to NULL through ON DELETE SET NULL.

2. Seasons and Characters (One-to-Many)

A season can be associated with the birthdays of multiple characters, while each character can have one birthday season.

Characters.birthday_season_id references Seasons.season_id.

The relationship is one-to-many (1:N).

Birthday information is optional. A CHECK constraint ensures that birthday_season_id and birthday_day are either both provided or both NULL.

ON DELETE RESTRICT prevents deleting a season that is referenced by a character.

3. Seasons and Events (One-to-Many)

A season can contain multiple events, while each event belongs to exactly one season.

Events.season_id references Seasons.season_id.

The relationship is one-to-many (1:N).

The season_id field is required, ensuring that every event is associated with a season.

ON DELETE RESTRICT prevents deleting a season that is referenced by an event.

4. Characters and Gifts (Many-to-Many)

Characters can have preferences for multiple gifts, and the same gift can have different preference types for different characters.

This many-to-many (N:N) relationship is implemented through the associative table Gift_Preferences.

character_id references Characters.character_id.

gift_id references Gifts.gift_id.

The preference_type field stores whether a character loves, likes, dislikes, or hates a particular gift.

A composite primary key (character_id, gift_id) prevents duplicate entries for the same character and gift.

ON DELETE CASCADE automatically removes related preference records when a character or gift is deleted.

5. Characters and Characters (Recursive Many-to-Many)

The Relationships table establishes relationships between two characters, creating a recursive relationship within the Characters entity.

character_id_1 and character_id_2 both reference Characters.character_id.

The relationship is many-to-many (N:N), because a character can have relationships with multiple other characters.

The relationship_type field describes the connection between the two characters.

A CHECK constraint ensures that character_id_1 is always smaller than character_id_2, avoiding reversed duplicate pairs.

A UNIQUE constraint on character_id_1, character_id_2, and relationship_type prevents the same relationship type from being registered twice for the same pair.

ON DELETE CASCADE removes relationship records when one of the associated characters is deleted.

6. Crops and Seasons (Many-to-Many)

A crop can be grown in multiple seasons, and each season can support multiple crops.

This many-to-many (N:N) relationship is implemented through the associative table Crop_Seasons.

crop_id references Crops.crop_id.

season_id references Seasons.season_id.

A composite primary key (crop_id, season_id) prevents duplicate associations between the same crop and season.

ON DELETE CASCADE removes the associated records when a crop or season is deleted.

These relationships allow the database to answer queries involving multiple categories of information, such as finding characters by location, listing events by season, identifying gifts preferred by a character, and finding which crops can be grown in each season.
Stardew Pedia uses indexes to improve query performance when searching and joining records through frequently used foreign key columns.

The database defines six indexes:

idx_characters_birthday_season: indexes Characters.birthday_season_id, helping queries that search for characters by their birthday season.

idx_characters_location: indexes Characters.location_id, improving searches for characters based on their location.

idx_gift_preferences_gift: indexes Gift_Preferences.gift_id, helping retrieve characters associated with a particular gift.

idx_relationships_character_2: indexes Relationships.character_id_2, improving queries that search for relationships involving the second character.

idx_events_season: indexes Events.season_id, making it more efficient to retrieve events by season.

idx_crop_seasons_season: indexes Crop_Seasons.season_id, helping identify crops associated with a particular season.

Primary keys and UNIQUE constraints also create indexes in SQLite, supporting efficient searches and preventing duplicate records. Composite primary keys in Gift_Preferences and Crop_Seasons also prevent duplicate associations.

Image Storage Optimization

Initially, the project was designed to download all game-related images and store them locally in an img folder. This approach was implemented for the Seasons table, whose images are currently stored locally.

However, to reduce the amount of image data stored within the project and avoid unnecessarily increasing its storage requirements, the decision was made to use image URLs for the other entities instead of downloading every image.

The image_path columns were also configured to allow NULL values, making it possible to add image references gradually without requiring every record to have an image from the beginning. Image examples and references are still present in the project, but the local image storage method is currently used only for Seasons.

These decisions help keep the database and project files more manageable while allowing image references to be added or updated over time.

Although indexes improve read performance, they also require storage space and may add some overhead to INSERT, UPDATE, and DELETE operations.

## Limitations

Although Stardew Pedia aims to provide useful and accurate information, the database does not guarantee complete coverage or absolute accuracy of all game-related data.

The information was collected from online sources rather than directly extracted or verified against the game's original files. Therefore, some entries may contain outdated, incomplete, or potentially inaccurate information.

Another limitation is the absence of image URLs in the `Gifts` table, while other tables include image references.

The graphical interface displays the existing database as-is; it does not fill missing records or independently verify the information.
## Entity-Relationship Diagram

![Stardew Pedia Entity-Relationship Diagram](img/ER_Diagram.png)
##
## Video

Project demonstration video: https://youtu.be/QONQa9Kw-k0