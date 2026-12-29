import csv
import os

import requests


class Auxito:
    file_path = "Dataset.csv"
    headers = {
        "sec-ch-ua-platform": '"Windows"',
        "Referer": "https://www.auxito.com/",
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/130.0.0.0 Safari/537.36"
        ),
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "sec-ch-ua": '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
        "sec-ch-ua-mobile": "?0",
    }
    params = {"v": "20919"}

    def target_url(self):
        for year in range(1946, 2025, 1):
            url = (
                "https://cdn.shopify.com/s/files/1/0012/8063/9049/files/"
                f"{year}-auxitoled-03-year-0919.json"
            )
            print(f"\nCurrently Scraping Year: {year}\n")
            response = requests.get(
                url=url,
                params=self.params,
                headers=self.headers,
                timeout=30,
            )
            response.raise_for_status()
            self.scrap(response)

    def scrap(self, response):
        json_data = response.json()
        file_exists = os.path.exists(self.file_path) and os.path.getsize(self.file_path) > 0

        with open(self.file_path, mode="a+", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(
                    ["Year", "Category", "Car Make", "Model", "Bulb Type", "Collection URL"]
                )

            try:
                for year, categories in json_data.items():
                    for category, makes in categories.items():
                        for make, models in makes.items():
                            for model, data in models.items():
                                if (
                                    isinstance(data, dict)
                                    and "/" in data
                                    and isinstance(data["/"], dict)
                                    and "/" in data["/"]
                                ):
                                    bulb_types = data["/"]["/"]
                                    for bulb_type, details in bulb_types.items():
                                        collection_urls = details.get("/", [])
                                        if collection_urls:
                                            for url in collection_urls:
                                                writer.writerow(
                                                    [
                                                        year,
                                                        category,
                                                        make,
                                                        model,
                                                        bulb_type,
                                                        url,
                                                    ]
                                                )
                                        else:
                                            writer.writerow(
                                                [
                                                    year,
                                                    category,
                                                    make,
                                                    model,
                                                    bulb_type,
                                                    "No URL",
                                                ]
                                            )
                                else:
                                    print(f"No valid data for {model}")
            except KeyError as e:
                print(f"Key error: {e}")

        print(f"Data successfully saved to {self.file_path}")


if __name__ == "__main__":
    scraper = Auxito()
    scraper.target_url()
