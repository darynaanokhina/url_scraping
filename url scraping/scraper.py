from bs4 import BeautifulSoup
import requests
import time

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/44.0.2403.157 Safari/537.36',
    'Accept-Language': 'en-US, en;q=0.5'
}

def main(URL):
    webpage = requests.get(URL, headers=HEADERS)
    soup = BeautifulSoup(webpage.content, "lxml")
    try:
        title = soup.find("span", attrs={"id": "productTitle"})
        title_string = title.string.strip().replace(',', '')
    except AttributeError:
        title_string = "NA"
    print("Product Title =", title_string)
    try:
        price = soup.find("span", attrs={"class": "a-price-whole"})
        price_string = price.string.strip().replace(',', '')
    except AttributeError:
        price_string = "NA"
    print("Price =", price_string)
    try:
        rating = soup.find("span", attrs={"class": "a-icon-alt"})
        rating_string = rating.string.strip().replace(',', '')
    except AttributeError:
        rating_string = "NA"
    print("Rating =", rating_string)
    try:
        review_count = soup.find("span", attrs={"id": "acrCustomerReviewText"})
        review_string = review_count.string.strip().replace(',', '')
    except AttributeError:
        review_string = "NA"
    print("Review Count =", review_string)
    try:
        available = soup.find("div", attrs={"id": "availability"})
        available_string = available.find("span").string.strip().replace(',', '')
    except AttributeError:
        available_string = "NA"
    print("Availability =", available_string)

    with open(r"C:\Users\Admin\Desktop\url scraping\out.csv", "a", newline='', encoding='utf-8') as File:
        File.write(f"{title_string},{price_string},{rating_string},{review_string},{available_string}\n")

if __name__ == '__main__':
    # Clear file and write header row
    with open(r"C:\Users\Admin\Desktop\url scraping\out.csv", "w", encoding='utf-8') as f:
        f.write("Title,Price,Rating,Reviews,Availability\n")
    
    file = open("out.txt", "r")
    for link in file.readlines():
        main(link.strip())
        time.sleep(2)
    file.close()