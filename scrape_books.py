
# Web Scraping - Books to Scrape

# Step 1: Import required libraries
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

# Step 2: Starting website URL
url = "https://books.toscrape.com/"

# Step 3: Create empty lists
titles = []
prices = []

# Step 4: Start automatic page scraping
while url:

    print("Scraping page:", url)

    # Step 5: Send request to website
    response = requests.get(url, timeout=30)

    # Check whether request was successful
    response.raise_for_status()

    response.encoding = "utf-8"

    # Step 6: Read HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 7: Find all book containers
    books = soup.find_all(
        "article", class_="product_pod"
    )

    # Step 8: Extract book titles and prices
    for book in books:

        title = book.h3.a["title"]

        price = book.find(
            "p", class_="price_color"
        ).text

        titles.append(title)
        prices.append(price)

    print("Books found on this page:", len(books))

    # Step 9: Find the Next button
    next_page = soup.find("li", class_="next")

    if next_page:

        # Extract next page link
        next_link = next_page.find("a")

        # Convert relative URL into complete URL
        next_url = urljoin(url, next_link["href"])

        # Update URL for the next loop
        url = next_url

    else:

        # Stop when there are no more pages
        url = None

# Step 10: Create Pandas DataFrame
df = pd.DataFrame({
    "Title": titles,
    "Price": prices
})

# Step 11: Display dataset
print("\nFinal Dataset:")
print(df)

# Step 12: Display total records
print("\nTotal books collected:", len(df))

# Step 13: Export dataset to CSV
df.to_csv(
    "books_dataset.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nCSV file created successfully!")

# Step 14: Display first five records
print("\nFirst five books:")
print(df.head())

# Step 15: Display dataset information
print("\nDataset Information:")
print(df.info())
