import pandas as pd
import requests
from bs4 import BeautifulSoup


class ProductScraper:
    def __init__(self, input_csv, output_csv, cookies=None):
        self.cookies = cookies or {}
        self.input_csv = input_csv
        self.output_csv = output_csv
        self.headers = {
            "accept": "*/*",
            "accept-language": "en-US,en;q=0.9",
            "priority": "u=1, i",
            "referer": "https://www.auxito.com/",
            "sec-ch-ua": '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/130.0.0.0 Safari/537.36"
            ),
            "x-requested-with": "XMLHttpRequest",
        }
        self.params = {
            "view": "quick-view",
        }
        self.data = pd.read_csv(input_csv)
        self.unique_urls = self.data["Collection URL"].dropna().unique()

    def fetch_data(self, url):
        """Fetch product details from a single Auxito collection URL."""
        full_url = f"https://www.auxito.com{url}"
        try:
            response = requests.get(
                full_url,
                params=self.params,
                headers=self.headers,
                cookies=self.cookies,
                timeout=30,
            )
            response.raise_for_status()
            soup = BeautifulSoup(response.content, "html.parser")

            product_elements = soup.find_all("div", class_="productitem")
            product_details = []

            for product_element in product_elements:
                name_element = product_element.find("h3", class_="productitem--title")
                name = name_element.get_text(strip=True) if name_element else "No Name"

                link_tag = name_element.find("a", href=True) if name_element else None
                product_url = link_tag["href"] if link_tag else "No URL"

                full_price_element = product_element.find("div", class_="price--compare-at")
                discounted_price_element = product_element.find("div", class_="price--main")
                full_price = (
                    full_price_element.get_text(strip=True)
                    if full_price_element
                    else "No Full Price"
                )
                discounted_price = (
                    discounted_price_element.get_text(strip=True)
                    if discounted_price_element
                    else "No Discounted Price"
                )

                product_details.append(
                    {
                        "name": name,
                        "product_url": product_url,
                        "full_price": full_price,
                        "discounted_price": discounted_price,
                    }
                )

            return product_details
        except requests.exceptions.RequestException as e:
            print(f"Request error for {full_url}: {e}")
            return None
        except Exception as e:
            print(f"Error parsing {full_url}: {e}")
            return None

    def assign_extracted_data(self, url_data):
        """Flatten extracted product listings and save to CSV."""
        all_product_data = []

        for url, products in url_data.items():
            for product in products:
                all_product_data.append(
                    {
                        "source_url": url,
                        "name": product["name"],
                        "product_url": product["product_url"],
                        "full_price": product["full_price"],
                        "discounted_price": product["discounted_price"],
                    }
                )

        df = pd.DataFrame(all_product_data)
        df.to_csv("scraped_data.csv", index=False)
        print("Data has been saved to scraped_data.csv")

    def save_to_csv(self):
        """Save the input dataset to the configured output CSV file."""
        self.data.to_csv(self.output_csv, index=False)

    def process_urls(self):
        """Fetch product details for each unique collection URL."""
        url_data = {}
        print(f"Total unique URLs to process: {len(self.unique_urls)}")

        for url in self.unique_urls:
            print("Sending request to URL:", url)
            data = self.fetch_data(url)
            if data:
                url_data[url] = data

        self.assign_extracted_data(url_data)


def main(input_csv="updated_file.csv", output_csv="updated_data.csv", cookies=None):
    scraper = ProductScraper(input_csv, output_csv, cookies=cookies)
    scraper.process_urls()
    scraper.save_to_csv()


if __name__ == "__main__":
    main()
