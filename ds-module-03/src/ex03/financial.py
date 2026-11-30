#!/usr/bin/env python3
from bs4 import BeautifulSoup
import requests, re
import sys, time

def valid_url(soup):
    title = soup.find('title')

    if not re.search(r'income statement', title.text, re.IGNORECASE):
        raise ValueError('Invalid URL. Not an Income Statement page. Check ticker or URL')

def parser(field, table):
    found_field = False
    for row in table:
            title = row.find('div', class_='rowTitle')

            if title and field.lower() in title.get('title','').lower():
                columns = row.find_all('div', class_ = 'column')
                value = [column.text.strip() for column in columns]
                found_field = True
                return value
    if not found_field:
        raise Exception('Field is not found')
    
def get_data(ticker,field):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
        "Connection": "keep-alive"
    }

    url = f'https://finance.yahoo.com/quote/{ticker}/financials/'

    page = requests.get(url,headers=headers)
    soup = BeautifulSoup(page.text, 'html.parser')

    valid_url(soup)

    table = soup.find_all('div', class_ = re.compile(r'row', re.IGNORECASE))

    value = parser(field, table)
    return tuple(value)
        
def main():
    if len(sys.argv) != 3: 
        print('Enter ticker and field')
        return
    ticker = sys.argv[1]
    field = sys.argv[2]
    try:
        result = get_data(ticker,field)
        print(result)
    except Exception as e:
        print(e)

if __name__ == '__main__':
    time.sleep(5)
    main()