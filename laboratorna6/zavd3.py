import datetime
year = int(input("Введіть рік: "))
month = int(input("Введіть місяць: "))
day = int(input("Введіть день: "))
eventDate = datetime.date(year, month, day)
currentDate = datetime.date.today()
delta = eventDate - currentDate
print(f"Дата події: {eventDate}")
if delta.days > 0:
    print(f"До події залишилось: {delta.days} днів")
elif delta.days < 0:
    print(f"З події минуло {abs(delta.days)} днів")
elif delta.days == 0:
    print("Подія сьогодні!")