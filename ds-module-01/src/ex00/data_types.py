def data_types ():
    # по одному объекту каждого встроенного типа
    i = 666
    s = "Python"
    f = 3.14
    b = True
    l = ['Hello World', 512]
    d = {"Cluster":"Cheliabinsk","Name":"Joanegla"}
    t = (1,2,3)
    st = {1,2,3}

    # собираем имена типов и печатаем их списком
    output = [
        type(i).__name__,
        type(s).__name__,
        type(f).__name__,
        type(b).__name__,
        type(l).__name__,
        type(d).__name__,
        type(t).__name__,
        type(st).__name__,
    ]

    print(f"[{', ' .join(output)}]")
    
if __name__ == '__main__':
    data_types()