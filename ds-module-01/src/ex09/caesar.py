import sys

def caesar(text, shift): 
    # алфавит, по которому двигаем буквы
    dictionary = "abcdefghijklmnopqrstuvwxyz"
    res = ""
    for i in text:
        if i.isalpha() and i.lower() not in dictionary:
            print("Скрипт пока не поддерживает ваш язык")
            return
        if i.lower() in dictionary:
            index_i = dictionary.index(i.lower())
            new_index = (index_i + shift) % len(dictionary)

            if i.islower():
                res += dictionary[new_index]
            else:
                res += dictionary[new_index].upper()
        else:
            res += i
    print(res)

def main():
    if len(sys.argv) != 4:
        print("Введите caesar.py encode(или decode) текст для шифровки и размер сдвига")
        return
    
    try:
        shift = int(sys.argv[3])
    except ValueError:
        print('Введите числовое значение сдвига')
        return

    text = sys.argv[2]
    if not text:
        print("Введите текст")
        return

    if sys.argv[1] not in ["decode", "encode"]:
        print("Неверные настройки. Введите decode или encode")
        return
    # для дешифровки сдвигаем в обратную сторону
    if sys.argv[1] == "decode":
        shift = -shift

    caesar(text, shift)

if __name__ == '__main__':
    main()