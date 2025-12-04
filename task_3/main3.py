n = int(input("введите любое число - "))
factorial = 1

while n > 1:
    factorial *= n
    n -= 1

print(f"факториал данного числа = {factorial}")