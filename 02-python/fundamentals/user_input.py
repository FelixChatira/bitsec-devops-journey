from datetime import datetime
current_time = datetime.now()
recent_time = current_time.strftime("%H:%M")
hour = current_time.hour

if hour < 12: 
	msg = "morning"
elif  12 <= hour < 18:
	msg = "afternoon"
else:
	msg = "evening"

name = input("Please enter you name:" )
age = input("Please enter your age:" )
age = int(age)
new_age = age + 5

print("Good",msg, name, "you are", age, "of age now. In five years time you will be", new_age)
print("The current time is ", recent_time)
