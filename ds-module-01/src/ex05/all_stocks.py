import sys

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
    REVERSE_COMPANIES = {ticket: company for (company, ticket) in COMPANIES.items()}
    return COMPANIES, STOCKS, REVERSE_COMPANIES

def unhide(COMPANIES, STOCKS, REVERSE_COMPANIES):
    if len(sys.argv) != 2: 
        exit()

    input = sys.argv[1]
    
    # разбираем аргумент по запятым, внутри — по пробелам
    part = [key.split() for key in input.split(',')]
    if any(not key for key in part):
        return
    
    for piece in part:
        for x in piece:
            if x.capitalize() in COMPANIES:
                x = x.capitalize()
                print(f'{x} stock price is {STOCKS[COMPANIES[x]]}')
            elif x.upper() in STOCKS:
                x = x.upper()
                print(f'{x} is a ticker symbol for {REVERSE_COMPANIES[x]}')
            else:
                print(f'{x} is an unknown company or an unknown ticker symbol')

if __name__ == '__main__':
    COMPANIES, STOCKS, REVERSE_COMPANIES = database()
    unhide(COMPANIES, STOCKS, REVERSE_COMPANIES)