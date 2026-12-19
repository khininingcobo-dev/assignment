first =input("Enter your first name:").strip()
last =input("Enter your lastname:").strip()
bio_message =input("Write bio message:").strip()

username = (f"{first[0]}{last}").lower()

fullname = (f"{first} {last}".title())

print(f"{fullname}".title())

print (f"Your username is: {username}")

print(len(bio_message)) 

updated_bio = bio_message.replace("I am","I'm")

print(f"Updated Bio: {updated_bio}")