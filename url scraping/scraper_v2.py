from bs4 import BeautifulSoup
import requests
import time
from datetime import datetime

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/44.0.2403.157 Safari/537.36',
    'Accept-Language': 'en-US, en;q=0.5'
}

def get_links(url):
    webpage = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(webpage.content, "lxml")
    links = set()
    
    for a_tag in soup.find_all("a", attrs={"class": "a-link-normal aok-block"}):
        link = a_tag.get("href")
        if link:
            links.add("https://www.amazon.de" + link)
    
    return links

def main(URL, filename):
    webpage = requests.get(URL, headers=HEADERS)
    soup = BeautifulSoup(webpage.content, "lxml")
    # Extract product title
    try:
        title = soup.find("span", attrs={"id": "productTitle"})
        title_string = title.string.strip().replace(',', '')
    except AttributeError:
        title_string = "NA"
    print("Product Title =", title_string)
    # Extract price (may return NA if Amazon loads it dynamically via JavaScript)
    try:
        price = soup.find("span", attrs={"class": "a-price-whole"})
        price_string = price.string.strip().replace(',', '')
    except AttributeError:
        price_string = "NA"
    print("Price =", price_string)
    # Extract star rating
    try:
        rating = soup.find("span", attrs={"class": "a-icon-alt"})
        rating_string = rating.string.strip().replace(',', '')
    except AttributeError:
        rating_string = "NA"
    print("Rating =", rating_string)
    # Extract review count
    try:
        review_count = soup.find("span", attrs={"id": "acrCustomerReviewText"})
        review_string = review_count.string.strip().replace(',', '').replace('(', '').replace(')', '')
    except AttributeError:
        review_string = "NA"
    print("Review Count =", review_string)
    # Extract availability status
    try:
        available = soup.find("div", attrs={"id": "availability"})
        available_string = available.find("span").string.strip().replace(',', '')
    except AttributeError:
        available_string = "NA"
    print("Availability =", available_string)

    # Append scraped data as a new row in the CSV file
    with open(filename, "a", encoding='utf-8') as File:
        File.write(f'"{title_string}",{price_string},{rating_string},{review_string},{available_string}\n')

if __name__ == '__main__':
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"out_{timestamp}.csv"

    category_url = "https://www.amazon.de/-/en/gp/bestsellers/computers/429874031"
    
    print("Collecting links...")
    links = get_links(category_url)
    print(f"Found {len(links)} products")
    
    with open(filename, "w", encoding='utf-8') as f:
        f.write("Title,Price,Rating,Reviews,Availability\n")
    
    for link in links:
        main(link, filename)
        time.sleep(2)