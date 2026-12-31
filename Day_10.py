n = 16

if n <= 0:
    print("Not a power of two")

else:
    while n % 2 == 0:
        n = n // 2

    if n == 1:
        print("Power of Two")
    else:
        print("Not a power of Two")