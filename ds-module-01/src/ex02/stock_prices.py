import sys

# справочники: компания -> тикер и тикер -> цена
def database():
    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }
    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }
    return COMPANIES, STOCKS

# название компании из аргумента -> тикер -> цена
def unhide(COMPANIES, STOCKS):
    if len(sys.argv) != 2:
        return

    input = sys.argv[1].capitalize()

    if input in COMPANIES:
        price = COMPANIES[input]
        print(STOCKS[price])
    else:
        print('Unknown company')


if __name__ == '__main__':
    COMPANIES, STOCKS = database()
    unhide(COMPANIES, STOCKS)