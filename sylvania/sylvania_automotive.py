import csv
import json
import os
import random
import time

import requests
from dotenv import load_dotenv

load_dotenv()


class SylvaniaAutomotive:
    def __init__(self, input_csv="vehicles.csv", output_csv="models.csv"):
        self.input_csv = input_csv
        self.output_csv = output_csv
        self.captcha_token = os.getenv("SYLVANIA_CAPTCHA_TOKEN", "")
        self.request_id = os.getenv("SYLVANIA_REQUEST_ID", "")
        self.session = requests.Session()
        self.headers = {
            "accept": "*/*",
            "accept-language": "en-US,en;q=0.9",
            "priority": "u=1, i",
            "referer": "https://www.sylvania-automotive.com/",
            "sec-ch-ua": '"Google Chrome";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/129.0.0.0 Safari/537.36"
            ),
            "x-requested-with": "XMLHttpRequest",
        }

    def target_url(self):
        with open(self.input_csv, mode="r", newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                params = {
                    "captchaResponse": self.captcha_token,
                    "lookupType": "models",
                    "requestID": self.request_id,
                    "constructionYear": row["Year"],
                    "manufacturerId": row["ID"],
                }
                response = self.session.get(
                    "https://www.sylvania-automotive.com/on/demandware.store/"
                    "Sites-sylvaniaautomotive-Site/en_US/BulbFinder-GetDropdownValues",
                    params=params,
                    headers=self.headers,
                    timeout=30,
                )
                response.raise_for_status()
                time.sleep(round(random.random(), 1))
                self.scrap(response, row["Name"], row["Year"], row["ID"])

    def scrap(self, response, manu_name, year, manu_id):
        with open(self.output_csv, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(
                    ["Year", "Manufacture Name", "Manufacture ID", "Model ID", "Model Name"]
                )

            data = json.loads(response.content)
            vehicles = data.get("response", [])
            for vehicle in vehicles:
                print(
                    f"Year: {year}, Manufacture Name: {manu_name}, "
                    f"Manufacture ID: {manu_id}, Model ID: {vehicle['id']}, "
                    f"Model Name: {vehicle['name']}"
                )
                writer.writerow(
                    [year, manu_name, manu_id, vehicle["id"], vehicle["name"]]
                )


if __name__ == "__main__":
    scraper = SylvaniaAutomotive()
    scraper.target_url()
