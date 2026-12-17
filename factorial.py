def factorial(b):
    fact = 1
    for k in range(2, a + 1):
        fact *= k
    return fact

a = int(input("Введите число: "))
result = factorial(a)
print("Факториал ", a, "=", result)
