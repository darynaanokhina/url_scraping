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

## Notes

* Prices may return NA as Amazon loads pricing dynamically via JavaScript, which BeautifulSoup cannot access.
* A 2-second delay is built in between requests to avoid being blocked by Amazon.
