# CodeAlpha Web Scraping – Task 1

## Project Overview
This project was completed as part of the CodeAlpha Data Analytics Internship.

The objective is to collect book titles and prices from the public website Books to Scrape using Python.

## Tools and Libraries
- Python
- Requests
- BeautifulSoup
- Pandas

## Website
https://books.toscrape.com/

## Project Process
1. Connect to the website using Requests.
2. Extract HTML content.
3. Parse the HTML using BeautifulSoup.
4. Collect book titles and prices.
5. Navigate through all available pages.
6. Store the extracted information in a Pandas DataFrame.
7. Export the dataset to a CSV file.

## Dataset Details
- Total records: 1,000 books
- Columns: Title, Price
- Output file: books_dataset.csv

## How to Run
Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas
```

Run the Python file:

```bash
python scrape_books.py
```

## Files
- `scrape_books.py` – Python web scraping source code
- `books_dataset.csv` – Extracted book dataset

## Internship
CodeAlpha – Data Analytics Internship
Task 1: Web Scraping
