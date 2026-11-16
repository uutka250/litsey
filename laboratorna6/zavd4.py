import tkinter as tk
import random
import statistics
studGrades = {
    "Anna": [],
    "Ivan": [],
    "Olha": []
}
def gradesFunction(gradesCount):
    if gradesCount <= 0:
        print("Дані некоректні")
        exit()
    for key in list(studGrades.items()):
        grades = []
        for i in range(gradesCount):
            grades.append(random.randint(1,12))
            studGrades[key[0]] = grades
    print(studGrades)
    printGrades()
def printGrades():
    for key in list(studGrades.items()):
        if round(statistics.mean(key[1])) >= 10:
            print(f"{key[0]}: {key[1]} -> {statistics.mean(key[1])} -> високий")
        elif round(statistics.mean(key[1])) >= 8:
            print(f"{key[0]}: {key[1]} -> {statistics.mean(key[1])} -> середній")
        elif round(statistics.mean(key[1])) < 8:
            print(f"{key[0]}: {key[1]} -> {statistics.mean(key[1])} -> низький")
root = tk.Tk()
root.title("Статистика учнів")
root.geometry("300x100")
label = tk.Label(root, text="Введіть число від 1 до 20. Це кількість оцінок для кожного учня. Програма рахує середню арифметичну, і говорить, чи задовільний результат.")
enterField = tk.Entry(root)
button = tk.Button(root, text="Сформувати звіт", command=lambda: gradesFunction(int(enterField.get())))
label.pack()
enterField.pack()
button.pack()
root.mainloop()