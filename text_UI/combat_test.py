import os
import text_UI.base as text_UI
import text_UI.options as Options
import combat.base as combat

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


def test():
    global running2 
    running2 = True
    global running3 
    running3 = True


    player = combat.combat()
    ename = combat.combat()
    def quit():
        global running2
        global running3
        running2 = False
        running3 = False
    while running2:
        if player.health <= 0:
            running2 = False
        while running3:
            print (f"player:{[player.attack_power,player.defense,player.equped_items,player.magic,player.speed]}")
            clear_console()
            options_string = ["quit"]
            options_funcs = [quit]
            text_UI.update(options_string, options_funcs)
            text_UI.UI_selection_options()
            text_UI.execute_select()
def start_test():
    clear_console()

    test()
        

def start():
    global running
    while running:
        
        clear_console()
        options_string = ["back","start_test"]
        options_funcs = [back,start_test]
        text_UI.update(options_string, options_funcs)
        text_UI.UI_selection_options()
        text_UI.execute_select()
        

