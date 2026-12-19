# Creating a professional system email generator

first = input("Enter your name: ").strip()
last = input ("Enter your last name: ").strip()

username = f"{first[0]}{last}"
print(f"Your email is: {username.lower()}@univeristy.co.za")