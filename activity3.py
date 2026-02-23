height = float(input("Enter your height"))
weight = float(input("Enter your weight"))

BMI = weight/(height/100)**2

print(f"The BMI is {BMI}")
if BMI <= 18.4:
    print("You are underweight ")
elif BMI < 24.9 :
    print("You are healthy ") 
elif BMI <= 29.9:
    print("you are overweight ")
else:
    print("You are Obease")
    ok