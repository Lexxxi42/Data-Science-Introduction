import sys

def main():
    if len(sys.argv) != 2:
        print('Введите имя файла')
        return
    with open(sys.argv[1], 'r') as file, open('employees.tsv', 'w') as table:
        table.write(f'Name\tSurname\tE-mail\n')
        file = file.read().splitlines()
        
        for email in file:
            if not email:
                continue
            
            # из адреса name.surname@domain берём имя и фамилию
            fio = email.split('@')[0].title().split('.')

            name = fio[0]
            surname = fio[1]

            table.write(f'{name}\t{surname}\t{email}\n')

if __name__ == '__main__':
    main()
