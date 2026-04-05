class ChatBook:
    def __init__(self):
        self.username = ""
        self.password = ""
        self.login_status = False
        self.menu()

    def menu(self):
        user_input = input
        ("""
            Welcome to ChatBook
            1. Press 1 to Sign up
            2. Press 2 to Sign In
            3. Press 3 to start writing a post
            4. Press 4 to message
            5. Exit
            Your Input : 
        """)
        if user_input == 1:
            pass
        elif user_input == 2:
            pass
        elif user_input == 3:
            pass
        elif user_input == 4:
            pass
        else:
            exit()

application = ChatBook()


