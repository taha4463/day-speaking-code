import pyttsx3

print("This code is written by TAHA SHAHZAD student of Sir Saddam")
a = int(input("Please enter a number (1-7): "))

engine = pyttsx3.init()

if a == 1:
    message = "Today the day is Monday"
elif a == 2:
    message = "Today the day is Tuesday"
elif a == 3:
    message = "Today the day is Wednesday"
elif a == 4:
    message = "Today the day is Thursday"
elif a == 5:
    message = "Today the day is Friday"
elif a == 6:
    message = "Today the day is Saturday"
elif a == 7:
    message = "Today the day is Sunday"
else:
    message = "Invalid input"

engine.say(message)
engine.runAndWait()
print(message)