n = int(input("Enter a number: "))
i = 0
while i < n:
    i += 1
    print(f"The sum of the first {i} natural numbers is {i * (i + 1) // 2}")