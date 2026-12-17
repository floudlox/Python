from math import sqrt

print("Введите коэффициенты для уравнения")
print("ax**2 + bx + c = 0:")
a = float(input("Введите коэффицент a."))
b = float(input("Введите коэффицент b."))
c = float(input("Введите коэффицент c."))
discr = b ** 2 - 4 * a * c
if discr > 0:
    x1 = (-b + sqrt(discr)) / (2 * a)
    x2 = (-b - sqrt(discr)) / (2 * a)
    print(x1, x2)
elif discr == 0:
    x = -b / (2 * a)
    print("x")
else:
    print("Нет корней.") def factorial(b):
