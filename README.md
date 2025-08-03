# 🏆 Sports Tournaments Calendar – GenAI Project

This project is a **GenAI-powered solution** that scrapes, organizes, and displays up-to-date tournaments across multiple sports. It includes:

✅ Tournament scraping scripts

✅ Data storage in SQLite

✅ Flask API

✅ UI mockup using HTML + jQuery


## 📁 Folder Structure

genai_sports_project/
├── app.py                    # Flask API and UI server
├── populate_db.py           # Script to populate SQLite DB from CSV
├── tournaments.db           # Final SQLite database
├── data/
│   └── all_tournaments.csv  # Combined tournament data
├── db/
│   └── schema.sql           # SQL schema for database
├── templates/
│   └── index.html           # Frontend UI
├── tournament_csvs/
│   └── cricket.csv, etc.    # (Optional) CSVs for individual sports
├── README.md                # You're reading it now
└── venv/                    # Python virtual environment


## 🧰 Requirements

* Python 3.x
* [pip]()
* [Google Chrome + matching ChromeDriver]()
* All tools/methods used are  **free** .

### Install dependencies : 

pip install -r requirements.txt
pip install flask selenium


## 🚀 How to Run

### 1. Scrape Data (Optional – already included)

You can scrape tournaments for different sports using Python scripts (e.g., scraper_cricket.py). Output is saved to .csv.
python scraper_cricket.py

### 2. Combine All CSVs (Already done)

Use your combine_csvs.py (optional script) to merge all sport CSVs into: data/all_tournaments.csv

### 3. Load Data into SQLite

python populate_db.py
Creates tournaments.db and loads all data from all_tournaments.csv.

### 4. Start Flask API and UI

python app.py

Then open your browser to: http://127.0.0.1:5000/
You’ll see a UI showing tournaments from the database.


## 📡 API Endpoint

| Route          | Method | Description                          |
| -------------- | ------ | ------------------------------------ |
| `/tournaments` | GET    | Returns JSON list of all tournaments |

### Example response:
[
  {
    "end_date": "01st Sep 2024",
    "id": 1,
    "image_url": "https://www.tournaments360...jpg",
    "level": "Local / Club",
    "sport": "Badminton",
    "start_date": "01st Sep 2024",
    "stream_links": "",
    "summary": "Beginners State Level Badminton Tournament - Starts on 01st Sep 2024",
    "tournament_name": "Beginners State Level Badminton Tournament",
    "url": "https://www.tournaments360.in/..."
  }
]


## 🖼️ UI Preview

The index.html UI displays tournament data in a table using jQuery and AJAX call to /tournaments.

### 💡 Features

* Scrapes sports tournaments using Selenium
* Stores data in structured SQLite DB
* Exposes data via RESTful API
* Clean, simple frontend using HTML + jQuery
* Uses only free tools and libraries

### 🧪 Bonus Features

* ✅ GET /tournaments API

* ✅ UI mockup displaying results

