num = int(input("Enter Number : "))

def revDigit(a):
    rev = 0
    while a >0 :
        digit = a % 10;
        rev = rev *10 + digit
        a = a // 10
    return rev

print(revDigit(num))