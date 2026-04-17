def myfunc(n):
    def multiply(a):
        return a * n
    return multiply

n = int(input("Enter the value to multiply by (n): "))
a = int(input("Enter the value to multiply (a): "))

result_func = myfunc(n)
result = result_func(a)

print("Result:", result)