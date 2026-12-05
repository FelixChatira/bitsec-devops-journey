name = input("Please type in your name: ")
age = input("Please type in your age: ")

try:
    age = int(age)

except ValueError:
    print("Please enter a valid age in number form!")

else:
    if age <= 0:
        print("Your age cannot be zero or less!")
    else:
        new_age = age + 5
        print(
            f"Welcome {name}!\n"
            f"Your current age is {age}.\n"
            f"In five years you will be {new_age} years old."
        )

finally:
    print("Age validation process completed.")
