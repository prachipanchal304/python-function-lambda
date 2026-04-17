def myfunc(n):
    def multiply(a):
        return a * n
    return multiply

n = int(input("Enter value for n: "))
a = int(input("Enter value to multiply: "))

result_func = myfunc(n)
result = result_func(a)

print("Result:", result)