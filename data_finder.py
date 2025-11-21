from bs4 import BeautifulSoup
import requests
import re

def find_price_1():
    r = requests.get("https://www.tgju.org/currency")
    soup = BeautifulSoup(r.text, "html.parser")
    s1 = soup.find("div", attrs= {"class": "fs-cell fs-sm-12 fs-xs-12 fs-md-12 fs-lg-12 fs-xl-6"})

    container = s1.find_all("tr")
    i = 1
    currecyDc = dict()
    while i < len(container):
        currecyDc[container[i].find("th").text] = container[i].find("td", attrs= {'class': 'nf'}).text

        i += 1
    return currecyDc

def find_price_2():
    r = requests.get("https://coinmarketcap.com/all/views/all/")
    soup = BeautifulSoup(r.text, "html.parser")
    soup.find("div", attrs= {"class": "cmc-table__table-wrapper-outer"})
    rows = soup.find_all("tr")
    # print(rows[3].find("td", attrs= {'class' : 'cmc-table__cell cmc-table__cell--sortable cmc-table__cell--right cmc-table__cell--sort-by__price'}).text)

    rows = soup.find_all("tr")
    i = 3
    currecyDc = dict()
    while i < 13:
        priceContainer = rows[i].find('td', attrs= {"class": 'cmc-table__cell cmc-table__cell--sortable cmc-table__cell--right cmc-table__cell--sort-by__price'}).text
        nameContainer = rows[i].find('td', attrs= {"class": "cmc-table__cell cmc-table__cell--sticky cmc-table__cell--sortable cmc-table__cell--left cmc-table__cell--sort-by__name"}).text
        tmp = re.search(r'[A-Z][a-z]+', nameContainer)
        nameContainer = (tmp.group() if tmp else nameContainer[len(nameContainer) // 2 :])
        currecyDc[nameContainer] = priceContainer
        i += 1

    return currecyDc
