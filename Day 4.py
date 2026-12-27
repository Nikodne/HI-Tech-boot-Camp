import random
test_seed = int(input("Create a seed number? "))
random.seed(test_seed)
name = input("give me every body's name using , as separation: ")
names = name.split(",")
randomSide = random.randint(0, len(names) - 1)
person = names[randomSide]
print(person + " is going to pay today bill")
