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
    i = 1
    for key in list(studGrades.items()):
        if round(statistics.mean(key[1])) >= 10:
            print(f"{key[0]}: {key[1]} -> {statistics.mean(key[1])} -> високий")
            globals()[f"studentLabel{i}"].config(text=f"{key[0]}: {key[1]} -> {round(statistics.mean(key[1]))} -> високий")
        elif round(statistics.mean(key[1])) >= 8:
            print(f"{key[0]}: {key[1]} -> {statistics.mean(key[1])} -> середній")
            globals()[f"studentLabel{i}"].config(text=f"{key[0]}: {key[1]} -> {round(statistics.mean(key[1]))} -> середній")
        elif round(statistics.mean(key[1])) < 8:
            print(f"{key[0]}: {key[1]} -> {statistics.mean(key[1])} -> низький")
            globals()[f"studentLabel{i}"].config(text=f"{key[0]}: {key[1]} -> {round(statistics.mean(key[1]))} -> низький")
        i = i + 1
root = tk.Tk()
root.title("Статистика учнів")
root.geometry("500x300")
label = tk.Label(root, text="Введіть число від 1 до 20. Це кількість оцінок для кожного учня.\nПрограма рахує середню арифметичну, і говорить,\n чи задовільний результат у кожного учня.")
enterField = tk.Entry(root)
button = tk.Button(root, text="Сформувати звіт", command=lambda: gradesFunction(int(enterField.get())))
label.pack()
enterField.pack()
button.pack()
studentLabel1 = tk.Label(root, text="")
studentLabel1.pack()
studentLabel2 = tk.Label(root, text="")
studentLabel2.pack()
studentLabel3 = tk.Label(root, text="")
studentLabel3.pack()
root.mainloop()