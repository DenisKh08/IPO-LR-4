a = int(input("Введите любое положительное число - "))

print(f"Четные числа от 0 до {a}:")
for i in range(0, a):
    if i % 2 == 0:
        print(i)
