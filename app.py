import requests
from bs4 import BeautifulSoup
import csv

url = "https://www.olx.in/items/q-car-cover"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/113.0 Safari/537.36"
}

response = requests.get(url, headers=headers)

if response.status_code != 200:
    print("Failed to fetch OLX page")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

with open("car_covers.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Location", "Link"])

    items = soup.find_all("li", {"class": "EIR5N"})

    for item in items:
        title = item.find("span", {"class": "_2tW1I"}).text if item.find("span", {"class": "_2tW1I"}) else "N/A"
        price = item.find("span", {"class": "_89yzn"}).text if item.find("span", {"class": "_89yzn"}) else "N/A"
        location = item.find("span", {"class": "tjgMj"}).text if item.find("span", {"class": "tjgMj"}) else "N/A"
        link_tag = item.find("a", href=True)
        link = "https://www.olx.in" + link_tag["href"] if link_tag else "N/A"

        writer.writerow([title, price, location, link])

print("Scraping completed. Results saved in car_covers.csv")
