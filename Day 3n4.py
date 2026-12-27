print("welcome to the love calculator")
name1 = input("what is your name? \n")
name2 = input("what is their name? \n")
combined_string = name1 + name2
lower = combined_string.lower()
t = lower.count("t")
r = lower.count("r")
u = lower.count("u")
e = lower.count("e")
true = t + r + u + e

l = lower.count("l")
o = lower.count("o")
v = lower.count("v")
e = lower.count("e")
love = l + o + v + e

score = int(str(true) + str(love))
if (score < 10) or (score > 90):
   print(f"your love score is {score}, you go togther")
elif (score >= 40) and (score <= 50):
   print(f"your score is {score}, alright together")
else:
   print(f"your score is {score}  ")
