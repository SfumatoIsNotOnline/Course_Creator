import curses




def menu(stdscr, options, header: str = "Use ↑/↓ to move, ENTER to select"):
    """Single-choice menu with optional header."""
    curses.curs_set(0)
    idx = 0

    while True:
        stdscr.clear()
        h, w = stdscr.getmaxyx()

        # Draw header at the top
        stdscr.attron(curses.A_BOLD)
        stdscr.addstr(1, w//2 - len(header)//2, header)
        stdscr.attroff(curses.A_BOLD)

        # Draw options
        for i, option in enumerate(options):
            x = w//2 - len(option)//2
            y = h//2 - len(options)//2 + i
            if i == idx:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(y, x, option)
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(y, x, option)

        stdscr.refresh()
        key = stdscr.getch()

        if key == curses.KEY_UP and idx > 0:
            idx -= 1
        elif key == curses.KEY_DOWN and idx < len(options)-1:
            idx += 1
        elif key in [curses.KEY_ENTER, ord("\n")]:
            return options[idx]

def pmenu(options, header: str = "Use ↑/↓ to move, ENTER to select"):
    return curses.wrapper(menu, options, header)


# -------------------------
# Multi-choice version with header
# -------------------------
def multi_menu(stdscr, options, header: str = "Use ↑/↓ to move, SPACE to toggle, ENTER to confirm"):
    curses.curs_set(0)
    idx = 0
    selected = set()

    while True:
        stdscr.clear()
        h, w = stdscr.getmaxyx()

        # Draw header
        stdscr.attron(curses.A_BOLD)
        stdscr.addstr(1, w//2 - len(header)//2, header)
        stdscr.attroff(curses.A_BOLD)

        # Draw options
        for i, option in enumerate(options):
            mark = "[x]" if i in selected else "[ ]"
            text = f"{mark} {option}"
            x = w//2 - len(text)//2
            y = h//2 - len(options)//2 + i

            if i == idx:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(y, x, text)
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(y, x, text)

        stdscr.refresh()
        key = stdscr.getch()

        if key == curses.KEY_UP and idx > 0:
            idx -= 1
        elif key == curses.KEY_DOWN and idx < len(options)-1:
            idx += 1
        elif key == ord(" "):
            if idx in selected:
                selected.remove(idx)
            else:
                selected.add(idx)
        elif key in [curses.KEY_ENTER, ord("\n")]:
            return [options[i] for i in selected]

def pmulti(options, header: str = "Use ↑/↓ to move, SPACE to toggle, ENTER to confirm"):
    return curses.wrapper(multi_menu, options, header)

# ---------------------------
# functions to stop repition 
# ---------------------------

def yesno(message:str):
    yn: list[str] = ["yes", "no"]
    h = "🔴 "+message+"\n "
    selected_types = pmenu(yn, h)
    print("Selected course types:", selected_types)
    return selected_types 
    
# ---------------------------
# functions for  other things 
# ---------------------------

def textbox(stdscr, prompt="Enter text: "):
    curses.curs_set(1)  # show cursor
    stdscr.clear()
    h, w = stdscr.getmaxyx()

    # Draw prompt
    stdscr.addstr(1, 2, prompt)

    # Create a window for the "textbox"
    box_h, box_w = 3, 40
    box_y, box_x = 3, 2
    win = curses.newwin(box_h, box_w, box_y, box_x)
    win.box()

    # Input area inside the box
    text = ""
    cursor_x = 1
    while True:
        win.addstr(1, 1, text + " " * (box_w - 2 - len(text)))
        win.move(1, cursor_x)
        stdscr.refresh()
        win.refresh()

        key = stdscr.getch()

        if key in (curses.KEY_ENTER, ord("\n")):
            break
        elif key in (curses.KEY_BACKSPACE, 127):
            if len(text) > 0:
                text = text[:-1]
                cursor_x -= 1
        elif 32 <= key <= 126:  # printable chars
            if len(text) < (box_w - 3):  # keep inside box
                text += chr(key)
                cursor_x += 1

    curses.curs_set(0)
    return text

def ptextbox(prompt="Enter text: "):
    return curses.wrapper(textbox, prompt)
