import os
import time
import keyboard

spaces = 0
last_spaces = 1
spp = 1
last_spp = spp
sps = 0
last_sps = sps
menu = 1
current_m = 0

os.system("cls")

def Menu1():
    print("\033[H", end="")
    print("\033[7E", end="")
    print("(1) 150  Spaces: +1  Spaces per press")
    print("(2) 275  Spaces: +2  Spaces per press")
    print("(3) 400  Spaces: +1  Spaces per second")
    print("(4) 525  Spaces: +4  Spaces per press")
    print("(5) 775  Spaces: +2  Spaces per second")
    print("(6) 1025 Spaces: +8  Spaces per press")
    print("(7) 1525 Spaces: +4  Spaces per second")
    print("(8) 2025 Spaces: +16 Spaces per press")
    print("(9) 3025 Spaces: +8  Spaces per second")
    print("(0) 4025 Spaces: +32 Spaces per press")
    print("\033[6;1H", end="")

def Menu2():
    print("\033[H", end="")
    print("\033[7E", end="")
    print("(1) 6025   Spaces: +16   Space per second")
    print("(2) 8025   Spaces: +64   Space per press")
    print("(3) 12025  Spaces: +32   Space per second")
    print("(4) 16025  Spaces: +128  Space per press")
    print("(5) 24025  Spaces: +64   Space per second")
    print("(6) 32025  Spaces: +256  Space per press")
    print("(7) 48025  Spaces: +128  Space per second")
    print("(8) 64025  Spaces: +512  Space per press")
    print("(9) 96025  Spaces: +256  Space per second")
    print("(0) 128025 Spaces: +1024 Space per press")
    print("\033[6;1H", end="")

def Update():
    global last_spaces, last_spp, last_sps, current_m 
    prints = 0
    if int(spaces) != last_spaces:
        print(f"\033[H\033[4E\033[8C{round(spaces)}      ")
        last_spaces = int(spaces)
        prints += 1
    if spp != last_spp:
        print(f"\033[H\033[2E\033[19C{spp}      ")
        last_spp = spp
        prints += 1
    if sps != last_sps:
        print(f"\033[H\033[3E\033[19C{sps}      ")
        last_sps = sps
        prints += 1
    if menu != current_m:
        if menu == 1:
            Menu1()
        if menu == 2:
            Menu2()
        if menu == 3:
            Menu3()
        current_m = menu
        print("\033[6;1H", end="")
    if prints > 0:
        print("\033[A" * prints + "\033[6;1H", end="")

key_states = {"space": False, "1": False, "2": False, "3": False}

def key(key):
    global key_states
    if keyboard.is_pressed(key):
        if not key_states[key]:
            key_states[key] = True
            return True

    else:
        key_states[key] = False
    return False

last_time = time.time()

print("Press the Space bar to get points")
print("Press esc to leave the game")
print("Spaces per Press:  ", spp)
print("Spaces per Second: ", sps)
print("Spaces:", spaces)
print("")
print("Press the number on the left to buy the Upgrade")
print("\033[H\033[4E")

Menu1()
Update()
print("\033[6;1H", end="")

while True:
    now = time.time()
    elapsed = now - last_time
    last_time = now
    spaces += sps*elapsed



    if keyboard.is_pressed("esc"):
        os.system("cls")
        print("\033[H", end="")
        break

    if key("space"):
            spaces += spp

    if key("left") and menu > 1:
        menu -= 1

    if key("right") and menu < 2:
        menu += 1

    if menu == 1:
        if key("1") and int(spaces) >= 150:
                    spp += 1
                    spaces -= 150

        if key("2") and int(spaces) >= 275:
                    spp += 1
                    spaces -= 275

        if key("3") and int(spaces) >= 400:
                    spp += 1
                    spaces -= 400

        if key("4") and int(spaces) >= 525:
                    spc += 4
                    spaces -= 525

        if key("5") and int(spaces) >= 775:
                    sps += 2
                    spaces -= 775

        if key("6") and int(spaces) >= 1025:
                    spp += 8
                    spaces -= 1025

        if key("7") and int(spaces) >= 1525:
                    sps += 4
                    spaces -= 1525

        if key("8") and int(spaces) >= 2025:
                    spp += 16
                    spaces -= 2025

        if key("9") and int(spaces) >= 3025:
                    sps += 8
                    spaces -= 3025

        if key("0") and int(spaces) >= 4025:
                    spp += 32
                    spaces -= 4025

    if menu == 2:
        if key("1") and int(spaces) >= 4025:
                    spp += 32
                    spaces -= 4025

    if menu == 3:
        if keyboard.is_pressed("1") and (round(spaces) >= 150):
            spp += 1
            spaces -= 150
        if keyboard.is_pressed("1") and (round(spaces) >= 275):
            spp += 1
            spaces -= 100

    Update() 

    time.sleep(0.01)