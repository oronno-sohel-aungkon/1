# Ask the user for their age
age = int(input("Please enter your age: "))

# Use conditional statements to check the age
if age >= 18:
    print("You are an adult and can vote.")
elif age >= 13:
    print("You are a teenager.")
else:
    print("You are a child.")
