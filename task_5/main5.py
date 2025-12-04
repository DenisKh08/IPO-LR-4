n = int(input("введите любое положительное число - "))

print(f"Четные числа от 0 до {n}:")

for i in range(1, n):
    if i % 2 == 1:
        print(i)