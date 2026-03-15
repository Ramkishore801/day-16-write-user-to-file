username = input("Enter username: ")
password = input("Enter password: ")

file = open("users.txt", "w")

file.write(username + "\n")
file.write(password)

file.close()

print("User saved successfully.")
