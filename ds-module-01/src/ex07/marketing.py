import sys

def database():
    clients = [
        'andrew@gmail.com',
        'jessica@gmail.com',
        'ted@mosby.com',
        'john@snow.is',
        'bill_gates@live.com',
        'mark@facebook.com',
        'elon@paypal.com',
        'jessica@gmail.com'
    ]

    participants = [
        'walter@heisenberg.com',
        'vasily@mail.ru',
        'pinkman@yo.org',
        'jessica@gmail.com',
        'elon@paypal.com',
        'pinkman@yo.org',
        'mr@robot.gov',
        'eleven@yahoo.com'
    ]

    recipients = [
        'andrew@gmail.com',
        'jessica@gmail.com',
        'john@snow.is'
    ]
    return clients, participants, recipients

# множества убирают повторяющиеся адреса
def make_set(clients, participants, recipients):
    set_clients = set(clients)
    set_participants = set(participants)
    set_recipients = set(recipients)
    return set_clients, set_participants, set_recipients

def unhide(set_clients, set_participants, set_recipients):    
    inpt = sys.argv[1]

    if inpt == 'call_center':
        for x in set_recipients:
            if x in set_clients:
                set_clients.remove(x)
        print(set_clients)
    elif inpt == 'potential_clients':
        for x in set_clients:
            if x in set_participants:
                set_participants.remove(x)
        print(set_participants)
    elif inpt == 'loyalty_program':
        for x in set_participants:
            if x in set_clients:
                set_clients.remove(x)
        print(set_clients)


if __name__ == '__main__':
    if len(sys.argv) == 2:
        clients, participants, recipients = database()
        set_clients, set_participants, set_recipients = make_set(clients, participants, recipients)
        unhide(set_clients, set_participants, set_recipients)
    else:
        print('Неверное название задачи. Введите call_center, potential_clients или loyalty_program')