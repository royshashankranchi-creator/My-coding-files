from cryptography.fernet import Fernet
import os

key_file = "key.key"

def generate_key():
    key = Fernet.generate_key()
    with open(key_file,'wb') as f:
        f.write(key)

def load_key():
    if not os.path.exists(key_file):
        generate_key()
    with open(key_file,'rb') as f:
        return f.read()

def encrypt_password(password : str) -> bytes:
    key = load_key()
    f = Fernet(key)
    return f.encrypt(password.encode())

def decrypt_password(password : bytes) -> str:
    key = load_key()
    f = Fernet(key)
    return f.decrypt(password).decode()



def add():
    name = input("Enter your username : ")
    password = input("Enter your password : ")
    encrypt_passw = encrypt_password(password).decode()
    with open('password.txt','a') as f :
        f.write(name + "|" + encrypt_passw + '\n')

def view():
    with open('password.txt','r') as f :
        for line in f.readlines():
            data = line.rstrip()
            user,encrypt_passw = data.split("|")
            decrypt_passw = decrypt_password(encrypt_passw.encode())
            print("User :",user, "password :",decrypt_passw)
        

master_password = input(" Type your master password: ")
while True:
    pwd = input("What you want to do ? Add a new one or view the exisiting one or q for quit ? Type (ADD/VIEW/Q)").lower()
    if pwd == "q":
        break
    if pwd == "add":
        add()

    elif pwd == "view":
        view()
    else:
        print("Invalid entry")