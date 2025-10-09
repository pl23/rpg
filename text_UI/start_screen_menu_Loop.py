import os
import text_UI.base as text_UI
import text_UI.templit as Options
import text_UI.combat_test as ct

def clear_console():
    """Clears the console screen based on the operating system."""
    if os.name == 'nt':  # For Windows
        os.system('cls')
    else:  # For Unix-like systems (Linux, macOS)
        os.system('clear')

text_UI = text_UI.text_UI()

running = True

def start_game():
    clear_console()
    pass

def options():
    clear_console()
    Options.start()

def combat_test():
    clear_console()
    ct.start()


def exit():
    global running
    print("Exiting the application...")
    running = False
    quit()

def start():
    global running
    while running:
        clear_console()
        
        options_string = ["Start", "Options", "Exit" ,"test combat"]
        options_funcs = [start_game, options, exit , combat_test]
        text_UI.update(options_string, options_funcs)
        text_UI.UI_selection_options()
        text_UI.execute_select()
        

