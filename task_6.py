num = int(input("Enter digits : "))

def sumDigit (n) :
    total = 0
    while n > 0:
        digit = n % 10
        total = total * 10 + digit
        n = n//10
    return total
print(sumDigit(num))