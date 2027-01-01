# paint wall calculator
import math
def paint_calc(height, width, cover):
    area = height * width
    num_cans = math.ceil(area / cover)
    print(f"You'll need {num_cans} cans of paints.")

test_h = int(input("Height of wall: "))
test_w = int(input("Width of wall: "))
coverage = 5
paint_calc(height = test_h, width = test_w, cover = coverage)

# prime number checker
def prime_checker(number):
    is_prime = True
    for i in range(2, number - 1):
        if number % i == 0:
            is_prime = False
    if is_prime:
        print("It's a prime number.")
    else:
        print("It's not a prime number.")
prime_checker(int(input("Check this number: ")))



