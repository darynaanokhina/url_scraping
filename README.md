This repository contains an Amazon product web scraper built following a guided exercise from [GeeksforGeeks](https://www.geeksforgeeks.org/python/scraping-amazon-product-information-using-beautiful-soup/).

It reads a list of Amazon product URLs from `out.txt` and scrapes the following information from each page:

* Product title
* Price
* Star rating
* Review count
* Availability

Output is saved to `out.csv` with a header row, overwritten fresh on each run.

## Credit

* Exercise: GeeksforGeeks — "Scraping Amazon Product Information using Beautiful Soup"
* Libraries: BeautifulSoup, requests, lxml

## How to run

1. Install dependencies:

```
pip install bs4 lxml requests
```

2. Add Amazon product URLs to `out.txt`, one per line.

3. Run the scraper:

```
python scraper.py
```

## Version 2 (scraper_v2.py)

Improved version that automates the link collection process, removing the need for `out.txt`.

### Changes
* Links are collected automatically from an Amazon.de category page
* Each run saves to a new timestamped CSV file (e.g. `out_20260620_143022.csv`)
* Duplicate links are filtered out automatically

### Usage
Run directly with no setup needed:

## Notes

* Prices may return NA as Amazon loads pricing dynamically via JavaScript, which BeautifulSoup cannot access.
* A 2-second delay is built in between requests to avoid being blocked by Amazon.
* To scrape a different category, change the `category_url` variable in the script.
