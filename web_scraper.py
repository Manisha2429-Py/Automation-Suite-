import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    url = "https://quotes.toscrape.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")

    for i in range(len(quotes)):
        print(f"{i+1}. {quotes[i].text} - {authors[i].text}")

if __name__ == "__main__":
    scrape_quotes()