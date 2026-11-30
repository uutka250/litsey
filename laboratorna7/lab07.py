# ЗАВДАННЯ 1
linesCount = 0
wordsCount = 0
symbolsCount = 0
longestLine = ""
longestLineNumber = 0
words = []
with(open("./laboratorna7/text.txt", mode="r", encoding="utf-8")) as file:
    for line in file:
        linesCount += 1
        words = line.strip().split(" ")
        wordsCount += len(words)
        symbolsCount += len(line.strip())
        if len(line.strip()) > len(longestLine):
            longestLine = line.strip()
            longestLineNumber = linesCount
print(f"Кількість рядків: {linesCount}")
print(f"Кількість слів: {wordsCount}")
print(f"Кількість символів: {symbolsCount}")
print(f"Найдовший рядок №{longestLineNumber}: {len(longestLine)} символів")
print(f"Текст: {longestLine}")
# ЗАВДАННЯ 2
query = input("Введіть слово: ")
lineNumber = 0
with(open("./laboratorna7/text.txt", mode="r", encoding="utf-8")) as file:
    for line in file:
        lineNumber += 1
        words = line.lower().strip().split(" ")
        if query.lower() in words:
            print(f"{lineNumber}: {line.strip()}")
# ЗАВДАННЯ 3
studentTable = {}
grade = 0
with(open("./laboratorna7/students.txt", mode="r", encoding="utf-8")) as file:
    for line in file:
        print(line.strip())
        line = line.strip().split(";")
        grade = int(line[1])
        if(grade > 80):
            studentTable[line[0]] = grade
    sortedStudentTable = sorted(studentTable.items(), key=lambda x: x[1], reverse=True)
print(sortedStudentTable)
with(open("./laboratorna7/result.txt", mode="w", encoding="utf-8")) as file:
    for student in sortedStudentTable:
        file.write(f"{student[0]};{student[1]}\n")
# ЗАВДАННЯ 4
gradeSum = 0
gradesCount = 0
name = ""
finalArr = []
with(open("./laboratorna7/grades.csv", mode="r", encoding="utf-8")) as file:
    for line in file:
        row = line.strip().split(',')
        #print(row)
        if name == "":
            name = row[0]
            gradesCount += 1
            gradeSum += int(row[2])
        elif row[0] == name:
            gradesCount += 1
            gradeSum += int(row[2])
        else:
            print(f"{name} - оцінок: {gradesCount} - середній: {gradeSum / gradesCount}")
            finalArr.append(f"{name} - оцінок: {gradesCount} - середній: {gradeSum / gradesCount}")
            name = row[0]
            gradeSum = int(row[2])
            gradesCount = 1
    finalArr.append(f"{name} - оцінок: {gradesCount} - середній: {gradeSum / gradesCount}")
    print(finalArr)
    with(open("./laboratorna7/report.txt", mode="w", encoding="utf-8")) as file:
        for student in finalArr:
            file.write(f"{student}\n")