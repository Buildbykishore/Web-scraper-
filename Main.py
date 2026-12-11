
import requests
from bs4 import BeautifulSoup
import json


URL = "https://quotes.toscrape.com/"


def scrape_quotes():

    print("\n--- Web Scraper ---")

    try:
        response = requests.get(
            URL,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=10
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        quotes = []

        for item in soup.select(".quote"):

            text = item.select_one(".text").get_text(strip=True)
            author = item.select_one(".author").get_text(strip=True)

            tags = [
                tag.get_text(strip=True)
                for tag in item.select(".tags .tag")
            ]

            quotes.append({
                "quote": text,
                "author": author,
                "tags": tags
            })

        return quotes

    except requests.exceptions.RequestException as error:
        print("Network error:", error)
        return []

    except Exception as error:
        print("Scraping error:", error)
        return []


# Save data as text file
def save_txt(quotes):

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for index, item in enumerate(quotes, 1):

            file.write(f"{index}. {item['quote']}\n")
            file.write(f"Author: {item['author']}\n")
            file.write(f"Tags: {', '.join(item['tags'])}\n\n")

    print("Data saved to quotes.txt")


# Save data as JSON file
def save_json(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:

        json.dump(quotes, file, indent=4, ensure_ascii=False)

    print("Data saved to quotes.json")


# Display scraped data
def display_quotes(quotes):

    print("\n--- Extracted Quotes ---")

    for index, item in enumerate(quotes, 1):

        print(f"\n{index}. {item['quote']}")
        print("Author:", item["author"])
        print("Tags:", ", ".join(item["tags"]))


# Main program
while True:

    print("\n==============================")
    print(" WEB SCRAPER")
    print("==============================")

    print("1. Scrape Quotes")
    print("2. Display Quotes")
    print("3. Save as TXT")
    print("4. Save as JSON")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        quotes = scrape_quotes()

        if quotes:
            print(f"\nSuccessfully extracted {len(quotes)} quotes.")

    elif choice == "2":
        if "quotes" in globals() and quotes:
            display_quotes(quotes)
        else:
            print("Please scrape quotes first.")

    elif choice == "3":
        if "quotes" in globals() and quotes:
            save_txt(quotes)
        else:
            print("Please scrape quotes first.")

    elif choice == "4":
        if "quotes" in globals() and quotes:
            save_json(quotes)
        else:
            print("Please scrape quotes first.")

    elif choice == "5":
        print("Thank you for using Web Scraper!")
        break

    else:
        print("Invalid choice! Try again.")
      
