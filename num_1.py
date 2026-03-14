import math
print("калькулятор")
print("Операции кальулятора: +, -, *, / ")
a = float(input("Введите первое число: "))
operation = input("Выберите операцию: +, -, *, / ")
b = float(input("Введите второе число: "))
if operation == "+":
    print("Ваш ответ: ", a + b)
elif operation == "-":
    print("Ваш ответ: ", a-b)
elif operation == "*":
    print("Ваш ответ: ", a * b)
elif operation == "/":
    b == 0
    print("На 0 делить нельзя")
else:
    print("Ваш ответ: ", a / b)

             

