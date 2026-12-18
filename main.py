n = int(input("Enter how many prime numbers: "))
count = 0
num = 2
total = 0

if n < 1:
    print("Enter a positive number.")
else:
    while count < n:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            total += num
            count += 1
        num += 1

    print("Sum of first", n, "prime numbers is:", total)
