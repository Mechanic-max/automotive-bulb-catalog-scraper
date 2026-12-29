# Automotive Bulb Catalog Scraper

A multi-stage Python data extraction toolkit for collecting vehicle fitment mappings (year, make, model, bulb position/type) and product catalog pricing from Auxito and Sylvania Automotive.

> **Archive Notice:** This repository is an archived portfolio project. Target CDN file paths, HTML markup, and Demandware/BulbFinder API parameters on `auxito.com` and `sylvania-automotive.com` may have changed since these scripts were originally written.

## Features & Workflow

### 1. Auxito Fitment & Product Pipeline (`auxito/`)
- **`auxito.py`**: Iterates over model years (1946–2024) from Auxito's Shopify CDN fitment JSON files and flattens Year, Category, Car Make, Model, Bulb Type, and Collection URL into `Dataset.csv`.
- **`process.py`**: Reads `Dataset.csv` and builds quick-view search URLs for each vehicle/bulb combination, saving the enriched file to `updated_file.csv`.
- **`final_request.py`**: Deduplicates collection URLs from `updated_file.csv`, queries Auxito's quick-view endpoints, parses product names, URLs, compare-at prices, and sale prices with `BeautifulSoup`, and exports results to `scraped_data.csv`.

### 2. Sylvania Automotive Model Lookup (`sylvania/`)
- **`sylvania_automotive.py`**: Reads a `vehicles.csv` file (`Year`, `ID`, `Name`) and queries Sylvania's Bulb Finder dropdown endpoint to extract compatible vehicle models (`Model ID`, `Model Name`) into `models.csv`. Captcha and request tokens are loaded from environment variables.

## Project Structure

```text
automotive-bulb-catalog-scraper/
├── auxito/
│   ├── auxito.py                # Stage 1: Vehicle-to-bulb fitment JSON extractor
│   ├── process.py               # Stage 2: Search URL generator
│   └── final_request.py         # Stage 3: Product catalog & price scraper
├── sylvania/
│   └── sylvania_automotive.py   # Sylvania Bulb Finder model lookup scraper
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md
```

## Tech Stack

- **Python 3**
- **HTTP & Parsing:** `requests`, `beautifulsoup4`
- **Data Processing & Config:** `pandas`, `python-dotenv`

## Setup & Usage

1. Install dependencies:

   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate

   pip install -r requirements.txt
   ```

2. Run the Auxito 3-stage pipeline:

   ```bash
   cd auxito
   python auxito.py
   python process.py
   python final_request.py
   ```

3. Run the Sylvania model lookup scraper (requires a `vehicles.csv` with `Year,ID,Name` columns and `.env` configured from `.env.example`):

   ```bash
   cp .env.example .env
   cd sylvania
   python sylvania_automotive.py
   ```

## Disclaimer

This repository is provided for educational and portfolio demonstration purposes only. Respect target websites' Terms of Service, rate limits, and bot-protection mechanisms.
