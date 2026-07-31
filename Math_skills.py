from sense_hat import SenseHat
import random
import time

## initialized variables
s = SenseHat()
s.low_light = False
n = random.randint(0, 2)

## colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)

'''
The font dictionary created values for all numbers in a smaller form factor, the key number is a number from 0-9
and the value is a list, the list contains a str consisting of 3 units, each unit is a 1 or a 0
each value in the list is a row, and we have 5 rows, and each unit in the string is equivalent to a column and we are using
3 columns to display the number so think it like this 
* = off
0 = on 

if the value we chose is 1
 we will use an array of pixels of 5X3
      or in the array looks like
 * 0 *  010
 0 0 *  110
 * 0 *  010
 * 0 *  010
 0 0 0  111

'''
FONT = {
    "0": ["111", "101", "101", "101", "111"],
    "1": ["010", "110", "010", "010", "111"],
    "2": ["111", "001", "111", "100", "111"],
    "3": ["111", "001", "111", "001", "111"],
    "4": ["101", "101", "111", "001", "001"],
    "5": ["111", "100", "111", "001", "111"],
    "6": ["111", "100", "111", "101", "111"],
    "7": ["111", "001", "001", "001", "001"],
    "8": ["111", "101", "111", "101", "111"],
    "9": ["111", "101", "111", "001", "111"],
}
OFF = (0, 0, 0)
ON = (1, 1, 1)


def flash_screen(colour):
    if colour == "red":
        s.clear(RED)
        time.sleep(0.5)
        s.clear()
        time.sleep(0.5)
        s.clear(RED)
        time.sleep(0.5)

    elif colour == "green":
        s.clear(GREEN)
        time.sleep(0.5)
        s.clear()
        time.sleep(0.5)
        s.clear(GREEN)
        time.sleep(0.5)


def show_value(val, colour=WHITE):
    pixels = [OFF] * 64
    digits = str(val)
    if len(digits) == 1:
        placements = [(digits[0], 2)]  # one digit, roughly centers the digit on  the screen
    else:
        placements = [(digits[0], 0), (digits[1],
                                       4)]  # tens left, ones right, it puts the first number(tens) in the column 0 to column 2 and units from column 4 to 6
    print(placements)
    for ch, x_off in placements:  # creates ch (character brought from the joystic movement, and x-off or ofset from x to set the font in the right spot)
        glyph = FONT[ch]
        for row in range(5):  # iterate till 5, this is the piels we are using per row
            for col in range(3):  # iterate till 3 this is the pixels we are using per column
                if glyph[row][col] == "1":  # we consult the plyph value
                    x = x_off + col  # real location of x and y
                    y = 1 + row
                    pixels[y * 8 + x] = colour
    s.set_pixels(pixels)


def show_number(n):
    s.show_message(str(n), text_colour=WHITE, scroll_speed=0.09)
    return n


def show_operation(n):
    ops = ["+", "-", "X", "="]
    sign = ops[n]
    if sign == 0:
        s.show_message(sign, text_colour=RED, scroll_speed=0.07)
    elif sign == 1:
        s.show_message(sign, text_colour=RED, scroll_speed=0.07)
    elif sign == 2:
        s.show_message(sign, text_colour=RED, scroll_speed=0.07)
    else:
        s.show_message(sign, text_colour=RED, scroll_speed=0.07)
    return sign


def joystick_move():
    val = 0
    s.show_letter(str(val), text_colour=BLUE)
    last = 0
    while True:

        for event in s.stick.get_events():
            if event.action in ("pressed", "held"):
                now = time.time()
                if now - last < 0.15:
                    continue
                last = now

                if event.direction == "up":
                    val += 1
                elif event.direction == "down":
                    val -= 1
                show_value(val)  # helped from AI to understand on how to create a display of 2 digit nums
                # s.show_message(str(val), text_colour=BLUE, scroll_speed = 0.05) original solution for the problem of big number
                if event.direction == "middle" and event.action == "pressed":
                    return val


if __name__ == "__main__":
    s.show_message("Welcome to math skills", text_colour=BLUE, scroll_speed=0.08)
    s.show_message("Click enter to start", text_colour=BLUE, scroll_speed=0.07)
    waiting = True
    counter = 0
    while waiting:
        for event in s.stick.get_events():
            if event.action == "pressed" and event.direction == "middle":
                waiting = False

    while True:
        ops = random.randint(0, 2)
        n1 = random.randint(0, 9)
        n2 = random.randint(0, 9)
        answer = 0

        # for subtraction, make sure the bigger number is first → no negatives
        if ops == 1 and n2 > n1:
            n1, n2 = n2, n1

        show_number(n1)
        sign = show_operation(ops)
        show_number(n2)
        guess = joystick_move()

        if sign == "+":
            answer = n1 + n2
        elif sign == "-":
            answer = n1 - n2
        elif sign == "X":
            answer = n1 * n2

        if guess == answer:
            flash_screen("green")
            counter += 1
        else:
            flash_screen("red")
            s.show_message("You lose", text_colour=RED, scroll_speed=0.08)
            s.show_message("score", text_colour=RED, scroll_speed=0.08)
            s.show_message(str(counter), text_colour=RED, scroll_speed=0.08)
            break