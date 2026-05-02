import csv
import random
import time
from plyer import notification

quotes_list = []
with open("harvested_quotes.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        quotes_list.append(row[0])

print("Hourly Notifier Started! Keep this terminal open. Press Ctrl+C to stop.")

while True:
    random_quote = random.choice(quotes_list)
    print("Triggering notification for:", random_quote)

notification.notify(
    title="Hourly Inspiration 💡",
    message=random_quote,
    app_name="Quote Harvester",
    timeout=10
)

time.sleep(3600)