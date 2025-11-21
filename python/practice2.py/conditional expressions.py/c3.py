n = input("Enter your email: ")
s1 = "make a lot of money"
s2 = "buy now"

if (s1 in n )or (s2 in n):
    print("This is a spam email")
else:
    print("This is not a spam email")