import requests
import json
import csv
from bs4 import BeautifulSoup

url = "https://www.imdb.com/chart/moviemeter/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}


def main():

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    script_tag = soup.find("script", id="__NEXT_DATA__")

    if script_tag is None:
        print("Estrutura da página mudou ou acesso bloqueado.")
        print("Status code:", response.status_code)
        return

    data = json.loads(script_tag.string)

    movies = data["props"]["pageProps"]["pageData"]["chartTitles"]["edges"]

    with open("movies.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)
        writer.writerow(["Title", "Year", "Rating", "Movie ID"])

        for movie in movies:

            node = movie["node"]

            title = node.get("titleText", {}).get("text")
            year = node.get("releaseYear", {}).get("year")
            rating = node.get("ratingsSummary", {}).get("aggregateRating")
            movie_id = node.get("id")

            print(title, year, rating)

            writer.writerow([title, year, rating, movie_id])


if __name__ == "__main__":
    main()