def database():
    list_of_tuples = [
        ('Russia', '25'),
        ('France', '132'),
        ('Germany', '132'),
        ('Spain', '178'),
        ('Italy', '162'),
        ('Portugal', '17'),
        ('Finland', '3'),
        ('Hungary', '2'),
        ('The Netherlands', '28'),
        ('The USA', '610'),
        ('The United Kingdom', '95'),
        ('China', '83'),
        ('Iran', '76'),
        ('Turkey', '65'),
        ('Belgium', '34'),
        ('Canada', '28'),
        ('Switzerland', '26'),
        ('Brazil', '25'),
        ('Austria', '14'),
        ('Israel', '12')
    ]
    return list_of_tuples

def main(list_of_tuples):
    # список кортежей (страна, число) превращаем в словарь
    dictionary = dict(list_of_tuples)
    for value, key in dictionary.items():
        print(f'\'{key}\' : \'{value}\'')

if __name__ == '__main__':
    list_of_tuples = database()
    main(list_of_tuples)