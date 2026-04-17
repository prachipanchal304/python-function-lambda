def double(x):
    return x * 2

numbers = input("Enter numbers separated by spaces: ").split()

numbers = [int(num) for num in numbers]

doubled = []
for num in numbers:
    doubled.append(double(num))

print("Doubled list:", doubled)