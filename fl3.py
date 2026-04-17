def myfunc(n):
    def multiply(a):
        return a * n
    return multiply

n = int(input("Enter the multiplier (n): "))
a = int(input("Enter the number to multiply (a): "))

result_func = myfunc(n)
result = result_func(a)

print("Result:", result)