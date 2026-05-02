import requests
from bs4 import BeautifulSoup
import csv

url = "http://quotes.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")
quotes = soup.find_all("span", class_="text")

with open("harvested_quotes.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Daily Quotes"])
    for quote in quotes:
        writer.writerow([quote.text])
        print("Saved:", quote.text)