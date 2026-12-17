height = float(input("Введите ваш рост в сантиметрах."))
weight = float(input("Введите ваш вес в килограммах."))
bmi = weight /(height/100)**2
print("Ваш индекс массы тела.", bmi)
if bmi <= 18.5:
    print("Недостаточный вес.")
elif bmi <= 24.9:
    print("Обычный вес.")
elif bmi <= 29.9:
    print("Избыточный вес.")
else:
    print("Ожирение.")
