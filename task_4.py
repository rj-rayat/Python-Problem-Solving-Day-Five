first = int(input("First number : "))
middle = int(input("middle number : "))
last = int(input("last number : "))

def digit(a, b, c):
    if(a > b and a>c):
        return a
    elif(b > a and b > c):
        return b
    else:
        return c

print(digit(first, middle, last))