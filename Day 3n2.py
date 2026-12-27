print("LEAP YEAR")

year = int(input("What is the year to check: "))

if year % 400 == 0:
    print(f"The year {year} is a leap year.")

elif year % 100 == 0:
    print(f"The year {year} is not a leap year.")

elif year % 4 == 0:
    print(f"The year {year} is a leap year.")

else:
    print(f"The year {year} is not a leap year.")
