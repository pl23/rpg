import os
import text_UI.base as text_UI
import text_UI.templit as Options


def clear_console():
    """Clears the console screen based on the operating system."""
    if os.name == 'nt':  # For Windows
        os.system('cls')
    else:  # For Unix-like systems (Linux, macOS)
        os.system('clear')


text_UI = text_UI.text_UI()

running = True


def back():
    global running
    running = False
    print("Going back to the main menu...")


def start():
    global running
    running = True
    while running:
        clear_console()

        options_string = ["back"]
        options_funcs = [back]
        text_UI.update(options_string, options_funcs)
        text_UI.UI_selection_options()
        text_UI.execute_select()
