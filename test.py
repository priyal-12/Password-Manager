import hashlib
import getpass

password_manager = {}

def create_account():
    username = input("USERNAME: ")
    password = getpass.getpass("PASSWORD: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    password_manager[username] = hashed_password
    print("Account created!")
def login():
    username = input("USERNAME: ")
    password = getpass.getpass("PASSWORD: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    if username in password_manager.keys() and password_manager[username] == hashed_password:
        print("Logged in!")
    else:
        print("Invalid.")
def main():
    while True:
        choice = input("1 for create, 2 for login or 0 to exit: ")
        if choice == "1":
            create_account()
        elif choice == "2":
            login()
        elif choice == "0":
            break
        else:
            print("Invalid.")
if __name__ == "__main__":
    main()