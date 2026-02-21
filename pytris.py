# Python tetris

import sys
import time

# ROW,COL = 20,10   # Standard in tetris guidelines
ROW,COL = 10,5   # For easier testing
board = [[0 for _ in range(COL)] for _ in range(ROW)]

def print_board(board):
	for row in board:
		for ele in row:
			print(ele,end=" ")
		print(end="\n")

# def get_key():
#     """Get a single key press without waiting for Enter (cross-platform)"""
#     if sys.platform == 'win32':
#         import msvcrt
#         if msvcrt.kbhit():
#             return msvcrt.getch().decode('utf-8')
#     else:
#         import select
#         import termios
#         import tty
#
#         # Check if input is available without blocking
#         if select.select([sys.stdin], [], [], 0)[0]:
#             old_settings = termios.tcgetattr(sys.stdin)
#             try:
#                 tty.setraw(sys.stdin.fileno())
#                 key = sys.stdin.read(1)
#                 return key
#             finally:
#                 termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
#     return None

def temp_game_loop():
    running = True

    while running:

        key=get_key()

        if key:
            match key:
                case 'w':
                    print("Pressed w")
                case 'a':
                    print("Pressed a")
                case 's':
                    print("Pressed s")
                case 'd':
                    print("Pressed d")

import time
def game_loop():
    running = True
    player_x, player_y = 10, 5
    
    while running:
        # Display game state
        print(f"\nPlayer at ({player_x}, {player_y})")
        print("WASD to move, Q to quit")
        
        # Get input (returns immediately, doesn't block)
        key = get_key()
        
        # Process the key if one was pressed
        if key:
            if key.lower() == 'w':
                player_y -= 1
                print("Moved UP")
            elif key.lower() == 's':
                player_y += 1
                print("Moved DOWN")
            elif key.lower() == 'a':
                player_x -= 1
                print("Moved LEFT")
            elif key.lower() == 'd':
                player_x += 1
                print("Moved RIGHT")
            elif key.lower() == 'q':
                running = False
        
        # Small delay to control frame rate (game tick)
        time.sleep(0.05)  # ~20 FPS


# game_loop()
import sys, tty, termios, select

def get_key():
    """Returns key char or None (non-blocking)"""
    if select.select([sys.stdin], [], [], 0)[0]:
        return sys.stdin.read(1)
    return None

fd = sys.stdin.fileno()
old = termios.tcgetattr(fd)
try:
    tty.setcbreak(fd)   # single char input, no echo
    while True:
        key = get_key()
        if key == 'q':
            break
        elif key:
            print(f"Pressed: {key}")
        # game logic here
finally:
    termios.tcsetattr(fd, termios.TCSADRAIN, old)  # always restore!
