##Main.py creates the interface of the application by configuring a Menu object and running the program

from menu import Menu

def main():
    #Interface Function that creates a menu, adds options, and runs an input loop

    #Menu class
    menu = Menu()

    #Adds Options
    menu.add_option("Check available memory")
    menu.add_option("View network connections")
    menu.add_option("Display free RAM and swap")
    menu.add_option("Quit")

    #Gets user input
    menu.get_user_input()

if __name__ == "__main__":
    main()