a = int(input())
b = int(input())
optr = int(input())

# code here
match optr:
    case 1:
        c=a+b
        print(c)
    case 2:
        c=a-b
        print(c)
    case 3:
        c=a*b
        print(c)
    case _:
        print("Invalid Input")