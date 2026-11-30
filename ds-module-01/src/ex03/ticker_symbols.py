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
    # обратный справочник: тикер -> компания
    REVERSE_COMPANIES = {ticket: company for (company, ticket) in COMPANIES.items()}
    return COMPANIES, STOCKS, REVERSE_COMPANIES

# тикер из аргумента -> название компании и цена
def unhide(COMPANIES, STOCKS, REVERSE_COMPANIES):
    if len(sys.argv) != 2:
        return
    user_input = sys.argv[1]

    if user_input.upper() in STOCKS:
        user_input = user_input.upper()
        print(f'{REVERSE_COMPANIES[user_input]} {STOCKS[user_input]}')
    else:
        print('Unknown ticker')

if __name__ == '__main__':
    COMPANIES, STOCKS, REVERSE_COMPANIES = database()
    unhide(COMPANIES, STOCKS, REVERSE_COMPANIES)
