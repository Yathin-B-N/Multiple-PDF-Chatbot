from dotenv import load_dotenv

from Project.UserInterface.UI import UserInterface

def main():
    ui = UserInterface()
    ui.UI_main_window()
    load_dotenv()


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
