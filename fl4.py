def myfunc(n):
    def multiply(a):
        return a * n
    return multiply

num_to_double = int(input("Enter a number to double: "))
num_to_triple = int(input("Enter a number to triple: "))

mydoubler = myfunc(2)
mytripler = myfunc(3)

print("Doubled:", mydoubler(num_to_double))
print("Tripled:", mytripler(num_to_triple))