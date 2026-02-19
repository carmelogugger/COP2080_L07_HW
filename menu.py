# menu.py

##Menu.py define the Menu class
#The Menu class stores menu options, displays the menu, collects and validates user intput, and executes select Linux commands
import os

class Menu:
    #Menu class creates a command line menu where options can be added
    def __init__(self):
        #This constructor create the menu with an empty list of options
        self._options = []

    def add_option(self, option):
        ##Adds new options to the menu
        #parameter option -> This represents the menu options text
        self._options.append(option)
    
    def display_menu(self):
        #Displays the menu
        print("\n---- Menu ----")
        for index, option in enumerate(self._options, start = 1):
            print(f"{index}. {option}")
    
    def get_user_input(self):
        #Validates the user provided input
        while True:
            self.display_menu()
            user_input = input("Enter your choice (1-4): ").strip()

            #Validation
            try:
                choice = int(user_input)
                if 1 <= choice <= len(self._options):

                    if choice == 4:
                        print("Program exited")
                        break
                    else:
                        self.run_bash_cmd(choice)
                else:
                    print("Invalid selection. Please input a valid option.")
            except ValueError:
                print("invalid input. Please enter a number between 1-4.")
            
    def run_bash_cmd(self, option):
        ##Runs a Linux command based on user input
        #Used a dictionary for better visualization

        commands = {
            1: "free -h",       #Check available memory
            2: "netstat -an",   #View network connections
            3: "free -h",       #Display free RAM and swap
        }

        cmd = commands.get(option)

        if cmd:
            print(f"\nExecuting command: {cmd}\n")
            os.system(cmd)
        else:
            print("Invalid command selected.")