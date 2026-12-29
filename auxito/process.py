import pandas as pd


def create_search_url(row):
    """Build an Auxito quick-view search URL from vehicle and bulb metadata."""
    if pd.notna(row["Collection URL"]):
        category = row["Category"].replace(" ", "%20") if pd.notna(row["Category"]) else ""
        make = row["Car Make"].replace(" ", "%20") if pd.notna(row["Car Make"]) else ""
        model = row["Model"].replace(" ", "%20") if pd.notna(row["Model"]) else ""
        year = str(row["Year"]) if pd.notna(row["Year"]) else ""
        bulb_type = row["Bulb Type"].replace(" ", "%20") if pd.notna(row["Bulb Type"]) else ""

        return (
            f"https://www.auxito.com/pages/search-result"
            f"?q={category}_{make}_{model}_{year}_%2F_%2F_{bulb_type}_%2F_view=quick-view"
        )
    return None


def main(input_csv="Dataset.csv", output_csv="updated_file.csv"):
    df = pd.read_csv(input_csv)
    df["search"] = df.apply(create_search_url, axis=1)
    df.to_csv(output_csv, index=False)
    print(f"Saved processed URLs to {output_csv}")


if __name__ == "__main__":
    main()
