import requests
from bs4 import BeautifulSoup
import json

# Website URL
url = "https://quotes.toscrape.com/"

# Send request
response = requests.get(url)

# Check website response
if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    # Extract quotes
    quotes_data = []

    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text

        quotes_data.append({
            "quote": text,
            "author": author
        })

    # Save data in JSON file
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(quotes_data, file, indent=4, ensure_ascii=False)

    print("Quotes scraped successfully!")
    print("Data saved in quotes.json")

    for item in quotes_data:
        print(item["quote"])
        print("Author:", item["author"])
        print()

else:
    print("Failed to fetch website")