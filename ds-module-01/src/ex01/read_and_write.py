# читаем csv целиком в список строк
def openfile():
    with open('ds.csv', 'r') as file:
        lines = file.readlines()
    return lines

# меняем разделитель на табуляцию, не разбивая поля в кавычках
def replace(lines):
    with open('ds.tsv', 'w') as newfile:
        for line in lines:
            in_area=False
            current_area=''
            area=[]
            for char in line:
                if char == '"':
                    in_area = not in_area
                elif char == ',' and in_area == False:
                    area.append(current_area)
                    current_area=''
                else:
                    current_area += char
            area.append(current_area)
            area = '\t'.join(area)
            newfile.write(area)

if __name__ == '__main__':
    lines = openfile()   
    replace(lines) 