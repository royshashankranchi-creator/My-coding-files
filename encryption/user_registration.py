import json
import os


def encrypt_passw(password):
    return[ord(ch)for ch in password]

def decrypt_passw(encrypted_list):
    return"".join([chr(num)for num in encrypted_list])

def load_user() :
    if not os.path.exists("user.json"):
        return{}
    with open("user.json","r") as f:
        return json.load(f)
def save_user(users) :
    with open("user.json","w") as f:
        return json.dump(users, f , indent= 4 )

def signup():
    username = input("Enter your username : ")
    password = input("Enter password for your id : ")
    re_enter_password = input("Enter the password again : ")
    if re_enter_password != password:
        print("password doesn't matches.")
    users = load_user()  
    if username in users:
        print("user already exists")
        return
    users[username] = encrypt_passw(password)
    save_user(users)
    print("signup sucessful")

while True :
    insta = input(" type signup for signing in or q for quit : ").lower()
    if insta == "signup":
        signup()
    elif insta == "q":
        break
    else:
        print("invalid input")