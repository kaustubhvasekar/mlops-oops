class ChatBook:
    def __init__(self):
        self.username = ""
        self.password = ""
        self.login_status = False
        self.menu()

    def menu(self):
        user_input = input("""
            Welcome to ChatBook
            1. Press 1 to Sign up
            2. Press 2 to Sign In
            3. Press 3 to start writing a post
            4. Press 4 to message
            5. Exit
            Your Input : 
        """)
        if user_input == "1":
            self.signup()
        elif user_input == "2":
            self.signin()
        elif user_input == "3":
            self.write_post()
        elif user_input == "4":
            self.message()
        else:
            print("nothing to show , see ya !")
            exit()

    def signup(self):
        if self.login_status == False:
            email_id = input("Enter you email id : ")
            passwd = input("Enter you passwd : ")
            self.username = email_id
            self.password = passwd
            print("Sign Up successful !")
            print("\n")
            self.menu()
        else:
            print("You are already logged in, you can write a message or chat with your friend !")
    
    def signin(self):
        if self.login_status == False:
            if(self.username == "" and self.password == ""):
                print("Account does not exist, Please signup")
                self.menu()
            else:
                email_id = input("Enter you email id : ")
                passwd = input("Enter you passwd : ")
                if(email_id != self.username or self.password != passwd):
                    print("Incorrect username/password")
                    self.signin()
                else:
                    print("Successfully Signed In !")
                    self.login_status = True
                    self.menu()
        else:
            print("You are already logged in.")
            self.menu()

    def write_post(self):
        if self.login_status == True:
                print("You may start writing a post !")
                post_text = input("Write Your post : ")
                print(f"Your post : {post_text}")
        else:
            print("You have to sign in to use this feature")
        self.menu()

    def message(self):
        if self.login_status == True:
                print("You may message a friend !")
                your_message = input("Write Your message : ")
                print(f"Your message : {your_message}")
        else:
            print("You have to sign in to use this feature")
        self.menu()

application = ChatBook()


