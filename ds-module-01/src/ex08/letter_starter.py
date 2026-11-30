import sys

def main():
    if len(sys.argv) != 2:
        print("Введите только Email после \'python3 letter_starter.py\'")
        return
    
    with open ('employees.tsv', 'r') as file:        
        email = sys.argv[1]
        email_found = False

        # ищем адрес в таблице и здороваемся по имени из него
        for line in file:
            if email in line:
                email_found = True
                name = email.split('.')
                print(f'Dear {name[0].capitalize()}, welcome to our team.\nWe are sure that it will be a pleasure to work with you.\nThat’s a precondition for the professionals that our company hires')
                break
        if not email_found:
            print("email не найден")

if __name__ == '__main__':
    main()