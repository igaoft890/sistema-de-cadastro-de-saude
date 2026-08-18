print("=== Health Registration System ===")

name = input("Enter your name: ")
email = input("Enter your email: ")

height = float(input("Enter your height (m): "))
weight = float(input("Enter your weight (kg): "))

bmi = weight / (height ** 2)

print("\n=== Health Report ===")
print(f"Name: {name}")
print(f"Email: {email}")
print(f"Height: {height:.2f} m")
print(f"Weight: {weight:.2f} kg")
print(f"BMI: {bmi:.2f}")

if bmi < 18.5:
    print("Classification: Underweight")
elif bmi < 25:
    print("Classification: Normal weight")
elif bmi < 30:
    print("Classification: Overweight")
else:
    print("Classification: Obesity")
