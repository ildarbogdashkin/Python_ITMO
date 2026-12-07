import re
import pandas

def task1():
    with open("task1-ru.txt", encoding='utf-8') as file:
        file = file.read()
        words = re.findall(r"(?<=\s)[А-Яа-яA-Za-z]{3,5}(?=\s)", file)
        dig = re.findall(r"\d{4,}", file)
        print(words)
        print(dig)

def task2():
    with open("task2.html", encoding='utf-8') as file:
        file = file.read()
        tags = re.findall(r"<[A-Za-z][^>]*>", file)
        print(set(tags))

def task3():
    with open("task3.txt", encoding='utf-8') as file:
        file = file.read()
        ID = re.findall(r"(?<!\S)\d+(?!\S)", file)
        Name = re.findall(r"(?<!\S)[A-Za-z]+(?!\S)", file)
        mail = re.findall(r"(?<!\S)\S+@\S+(?!\S)", file)
        date = re.findall(r"(?<!\S)\d+-\d+-\d+(?!\S)", file)
        site = re.findall(r"(?<!\S)http://\S+|https://\S+(?!\S)", file)
        attr = [ID, Name, mail, date, site]
        df = pandas.DataFrame({
            "ID": ID,
            "Name": Name,
            "mail": mail,
            "date": date,
            "site": site
        })
        df.to_csv("registration.csv", index=False, sep=';')

def dop_task():
    with open("task_add.txt") as file:
        file = file.read()
        date_reg = r"\W\d{2}[-/.]\d{2}[-/.]\d{4}\W|\W\d{4}[-/.]\d{2}[-/.]\d{2}\W" # для аккуратного вывода дат
        date = re.findall(r"\W\d+[-/.]+\d+[-/.]+\d+\W", file)
        files = re.findall(r"\W.+[.]\w+\W", file)
        phone = re.findall(r"\W[+]\d+[-/.()]*\d*[-/.()]*\d*[-/.()]*\d*[-/.()]*\d*[-/.()]*\W", file)
        print(date)
        print(files)
        print(phone)

task1()
task2()
task3()
dop_task()