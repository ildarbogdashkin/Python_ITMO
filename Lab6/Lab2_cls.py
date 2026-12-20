from csv import reader
import os
import random
import xml.dom.minidom as minidom

class CSV:

    def __init__(self, table):
        self.table = table

    def title_count(self):
        count = 0
        for line in self.table:
            if len(line[1]) > 30:
                count += 1
        print(count)
        input()
        return

    def book_search(self):
        searchline = input("Введите автора: ")
        flag = 0
        for line in self.table:
            if searchline.lower() in line[3].lower() and float(line[7]) < 150:
                print(line[1])
                flag = 1
        if flag == 0:
            print("Таких авторов нет")
        input()

    def gen(self):
        numbers = [random.randint(1, len(self.table) - 1) for x in range(20)]
        with open("out.txt", "w") as outfile:
            for number in numbers:
                line = self.table[number]
                outfile.write(f"{line[3]}. {line[1]} - {line[6]}\n")

    def tags(self):
        tags = set()
        for line in self.table[1:]:
            a = line[12].split("#")
            for i in a:
                tags.add("#" + i)
        for i in tags:
            print(i)
        input()

    def popular(self):
        a = set()
        for line in self.table[1:]:
            a.add(int(line[8]))
        books = []
        a = sorted(a, reverse=True)
        for line in self.table[1:]:
            if int(line[8]) == a[0]: books.append(line[1])
        for i in range(20): print(books[i])
        input()

class XML:

    def __init__(self, data):
        self.data = data

    def parsing(self):
        dom = minidom.parseString(self.data)
        elements = dom.getElementsByTagName("Valute")
        valute_dict = {}
        for node in elements:
            Name = None
            Value = None
            for child in node.childNodes:
                if child.tagName == "Name":
                    Name = child.firstChild.data
                if child.tagName == "Value":
                    Value = child.firstChild.data
            valute_dict[Name] = Value
        for k in valute_dict.keys():
            print(k, valute_dict[k])
        input()

def get_table(t):
    if t == "csv":
        try:
            with open('books.csv', 'r') as csvfile:
                table = list(reader(csvfile, delimiter=";"))
                return table
        except FileNotFoundError:
            print("Нет файла")
            return 0
    elif t == "xml":
        with open("currency.xml", "r") as xmlf:
            data = xmlf.read()
        return data
    else:
        print("Нет файла")
        return 0

while True:
    os.system("cls")
    if get_table("csv") == 0 or get_table("xml") == 0:
        input()
        break
    table_csv = CSV(get_table("csv"))
    table_xml = XML(get_table("xml"))
    print(f"Меню:\n1 - кол. название больше 30 символов\n2 - Поиск по Автору\n3 - Генерация в файл\n"
          f"4 - Парсинг xml\n5 - Перечень тегов\n6 - популярные 20 книг")
    menu = input("Введите пункт меню: ")
    match menu:
        case "1":
            table_csv.title_count()
        case "2":
            table_csv.book_search()
        case "3":
            table_csv.gen()
        case "4":
            table_xml.parsing()
        case "5":
            table_csv.tags()
        case "6":
            table_csv.popular()
        case _:
            os.system("cls")
            break