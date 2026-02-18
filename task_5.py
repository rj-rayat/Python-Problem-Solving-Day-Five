num = int(input("Enter number : "))

def digit (a):
    fact = 1
    for i in range(1, a + 1):
        fact = fact * i
    return fact

print(digit(num))