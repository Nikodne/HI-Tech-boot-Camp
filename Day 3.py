print("BMI Calculator with there Categories")
height = input("Enter your height: ")
weight = input("Enter your weight: ")
bmi = float(weight) / (float(height) * float(height))
total = int(bmi)
if bmi < 18.5:
    print("under weight")
elif bmi < 25:
    print(f"your bmi is {total}, normal weight")
elif bmi < 30:
    print(f"your bmi is {total}, over weight")
elif bmi < 35:
    print(f"your bmi is {total}, obese weight")
else:
    print(f"your bmi is {total}, over obese weight")

##############################################
# ODD EVEN CALCULATOR
parity = int(input("enter a number: "))
if parity % 2 == 0:
   print("the number is even")
else:
   print("the number is odd")
