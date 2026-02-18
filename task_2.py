number = int(input("Enter your favourite digit : "))

def digit (a):
    if(a % 2 ==0 ):
        return "Number is Even"
    else:
        return "Number is odd"

print(digit(number))