from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time
import csv
import re
import os

CHROMEDRIVER_PATH = r"C:\Users\anush\Downloads\chromedriver-win32\chromedriver-win32\chromedriver.exe"

# Setup Selenium options
options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
service = Service(CHROMEDRIVER_PATH)

# List of sports with their URL suffix
sports = {
    "cricket": "cricket-tournaments",
    "football": "football-tournaments",
    "badminton": "badminton-tournaments",
    "running": "marathon-tournaments",
    "gym": "fitness-tournaments",
    "cycling": "cycling-tournaments",
    "swimming": "swimming-tournaments",
    "kabaddi": "kabaddi-tournaments",
    "yoga": "yoga-tournaments",
    "basketball": "basketball-tournaments",
    "chess": "chess-tournaments",
    "table_tennis": "table-tennis-tournaments"
}

# Create output folder (optional)
output_folder = "tournament_csvs"
os.makedirs(output_folder, exist_ok=True)

# Loop through each sport
for sport, url_suffix in sports.items():
    print(f"\n🔄 Scraping {sport.title()}...")

    url = f"https://www.tournaments360.in/tournaments/{url_suffix}"

    driver = webdriver.Chrome(service=service, options=options)
    driver.get(url)
    time.sleep(5)
    soup = BeautifulSoup(driver.page_source, "html.parser")
    driver.quit()

    cards = soup.find_all("div", class_="col-md-12 col-xs-12", itemprop="itemListElement")
    print(f"✅ {len(cards)} tournaments found for {sport}")

    tournaments = []

    for card in cards:
        try:
            title = card.find("h5", class_="add-title")
            name = title.get_text(strip=True) if title else "N/A"

            date_span = card.find("span", class_="info-row")
            if date_span:
                match = re.search(r"\d{1,2}[a-z]{2} \w+ \d{4}", date_span.get_text())
                start_date = match.group() if match else "TBA"
            else:
                start_date = "TBA"

            url_meta = card.find("meta", itemprop="url")
            tournament_url = "https://www.tournaments360.in/" + url_meta['content'] if url_meta else ""

            img_tag = card.find("img")
            image_url = img_tag['src'] if img_tag and 'src' in img_tag.attrs else ""

            stream_links = ""  # No streaming data found on this site

            tournaments.append({
                "Tournament Name": name,
                "Level": "Local / Club",
                "Start Date": start_date,
                "End Date": start_date,
                "Tournament Official URL": tournament_url,
                "Streaming Partners/Links": stream_links,
                "Tournament Image": image_url,
                "Summary of Tournament": f"{name} - Starts on {start_date}"
            })

        except Exception as e:
            print("❌ Error processing card:", e)

    # Save to CSV
    if tournaments:
        csv_file = os.path.join(output_folder, f"{sport}_tournaments.csv")
        with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=tournaments[0].keys())
            writer.writeheader()
            writer.writerows(tournaments)
        print(f"💾 Saved to {csv_file}")
    else:
        print(f"⚠️ No tournaments found for {sport}, skipping CSV.")

print("\n✅ All done! All CSVs saved in 'tournament_csvs' folder.")
