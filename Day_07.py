n = 234

temp = n
sum_digits = 0
product = 1

while temp > 0:
    digit = temp % 10

    sum_digits += digit
    product *= digit

    temp = temp // 10

result = product - sum_digits

print("Result:", result)