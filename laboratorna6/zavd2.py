import random
import statistics
gradesCount = int(input("Введіть кількість оцінок: "))
grades = []
for i in range(gradesCount):
    grades.append(random.randint(1,12))
print(grades)
print(f"Min: {min(grades)}")
print(f"Max: {max(grades)}")
print(f"Середнє: {statistics.mean(grades)}")
print(f"Медіана: {statistics.median(grades)}")
def goodGrades(grades):
    count = 0
    for i in range(len(grades)):
        if grades[i] >= 10:
            count = count + 1
    return count
print(f"Оцінок 10-12: {goodGrades(grades)}")