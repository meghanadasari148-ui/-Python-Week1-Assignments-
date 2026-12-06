
def check_even_odd(n):
    if n % 2 == 0:
        print(n, "is Even")
    else:
        print(n, "is Odd")


def check_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


number = int(input("Enter a number: "))

check_even_odd(number)

if check_prime(number):
    print(number, "is a Prime Number")
else:
    print(number, "is not a Prime Number")
