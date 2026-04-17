def is_odd(x):
    return x % 2 != 0

numbers = input("Enter numbers separated by spaces: ").split()

numbers = [int(num) for num in numbers]

odd_numbers = []
for num in numbers:
    if is_odd(num):
        odd_numbers.append(num)

print("Odd numbers:", odd_numbers)