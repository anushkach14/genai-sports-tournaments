import sqlite3
import csv

DB_NAME = "tournaments.db"
CSV_FILE = "data/all_tournaments.csv"
SCHEMA_FILE = "db/schema.sql"

# Connect to SQLite and load schema
conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

with open(SCHEMA_FILE, 'r') as f:
    schema_sql = f.read()
cur.executescript(schema_sql)

# Load CSV data
with open(CSV_FILE, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = [(
        row.get("Sport", ""),
        row.get("Tournament Name", ""),
        row.get("Level", ""),
        row.get("Start Date", ""),
        row.get("End Date", ""),
        row.get("Tournament Official URL", ""),
        row.get("Streaming Partners/Links", ""),
        row.get("Tournament Image", ""),
        row.get("Summary of Tournament", "")
    ) for row in reader]

cur.executemany('''
    INSERT INTO tournaments (
        sport, tournament_name, level, start_date, end_date, url,
        stream_links, image_url, summary
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
''', rows)

conn.commit()
conn.close()

print("✅ Data loaded into tournaments.db")
