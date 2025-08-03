-- schema.sql

DROP TABLE IF EXISTS tournaments;

CREATE TABLE tournaments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sport TEXT,
    tournament_name TEXT,
    level TEXT,
    start_date TEXT,
    end_date TEXT,
    url TEXT,
    stream_links TEXT,
    image_url TEXT,
    summary TEXT
);
