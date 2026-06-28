from dotenv import load_dotenv
from Project.UserInterface.UI import UserInterface


load_dotenv()


def main():

    ui = UserInterface()
    ui.UI_main_window()



if __name__ == "__main__":
    main()