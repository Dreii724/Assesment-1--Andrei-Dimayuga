# Exercise 3

name = input("Enter your full name: ")
hometown = input("Enter your hometown: ")

while True:
    try:
        age = int(input("Enter your age: "))
        break
    except ValueError:
        print("Please enter a number for your age.")

bio = {
    "Name": name,
    "Hometown": hometown,
    "Age": age
}

print(f"\nName: {bio['Name']}\nHometown: {bio['Hometown']}\nAge: {bio['Age']}")

