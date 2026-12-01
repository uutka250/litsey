# # ЗАВДАННЯ 1
digit1 = input("Введіть перше число: ")
digit2 = input("Введіть друге число: ")
operator = input("Введіть операцію: ")
try:
    digit1 = int(digit1)
    digit2 =int(digit2)
except ValueError:
    print("Помилка: потрібно ввести ціле число.")
if operator == "+":
    print(digit1 + digit2)
elif operator == "-":
    print(digit1 - digit2)
elif operator == "*":
    print(digit1 * digit2)
elif operator == "/":
    try:
        print(digit1 / digit2)
    except ZeroDivisionError:
        print("Помилка: неможливо ділити на нуль.")
else:
    print("Помилка: невідома операція.")
# # ЗАВДАННЯ 2
def checkGrade():
    while True:
        try:
            number = input("Введіть оцінку: ")
            if number.isdigit() == False:
                raise ValueError("Помилка: потрібно ввести ціле число.")
            number = int(number)
            if number < 1 or number > 12:
                raise ValueError("Помилка: оцінка має бути від 1 до 12.")
            return number
        except ValueError as e:
            print(e)

grade = checkGrade()
print(f"Прийнято: {grade}")

# # ЗАВДАННЯ 3
students_list = ["Олександр", "Марія", "Іван", "Софія", "Максим"]

grades_dict = {
    "математика": 10,
    "українська мова": 11,
    "історія": 9,
    "інформатика": 12,
    "англійська мова": 10
}

searchType = input("1 - учень, 2 - предмет: ")
if searchType == "1":
    try:
        studentIndex = int(input("Введіть індекс учня: "))
        if studentIndex < 0:
            raise IndexError
        print(f"Ім'я учня: {students_list[studentIndex]}")    
    except ValueError:
        print("Введені дані не є коректними числами!")
    except IndexError:
        print("Такого учня немає!")
elif searchType == "2":
    subjectName = input("Введіть назву предмету: ")
    try:
        grade = grades_dict[subjectName]
        print(f"Оцінка по цьому предмету: {grade}")
    except KeyError:
        print("Такого предмету немає!")
else:
    print("Такої опції нема!")

# ЗАВДАННЯ 4
try:
    with open("./laboratorna8/students.txt", "r", encoding="utf-8") as file:
        iterNum = 0
        acceptedCount = 0
        deniedCount = 0
        acceptedRows = []

        for line in file:
            iterNum += 1
            if not line.strip():
                print(f"Помилка в рядку {iterNum}: рядок порожній.")
                deniedCount += 1
                continue
            row = line.strip().split(';')
            if len(row) != 2:
                print(f"Помилка в рядку {iterNum}: неправильний формат або кількість полів.")
                deniedCount += 1
                continue
            try:
                intRow = int(row[1])
            except ValueError:
                print(f"Помилка в рядку {iterNum}: оцінка має бути цілим числом.")
                deniedCount += 1
                continue
            if intRow > 100 or intRow < 0:
                print(f"Помилка в рядку {iterNum}: оцінка має бути від 0 до 100.")
                deniedCount += 1
                continue
            print(f"Прийнято рядок {iterNum}")
            acceptedCount += 1
            acceptedRows.append(line)
        print(f"\nКількість прийнятих рядків: {acceptedCount}")
        print(f"Кількість відхилених рядків: {deniedCount}")
        with open("./laboratorna8/report.txt", "w", encoding="utf-8") as acceptedFile:
            acceptedFile.writelines(acceptedRows)
except FileNotFoundError:
    print("Файл не знайдено!")