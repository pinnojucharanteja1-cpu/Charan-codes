# Program to print prime numbers between 100 and 500

for num in range(100, 501):  # numbers from 100 to 500
    if num > 1:  # prime numbers are greater than 1
        is_prime = True
        for i in range(2, int(num**0.5) + 1):  # check divisibility up to sqrt(num)
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num)


