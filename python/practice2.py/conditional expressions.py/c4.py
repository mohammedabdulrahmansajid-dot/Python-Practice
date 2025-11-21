n = input("Enter your username: ")
if len(n)>10:
    print("more than 10 characters")
elif len(n)==10:
    print("equal to 10 characters")
else:
    print("less than 10 characters")