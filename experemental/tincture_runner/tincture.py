import random
import time
from enum import Enum

import keyboard
import pyautogui

from poe_core.window import Window


COOLDOWN_CHECK_POSITION = (312, 1073)  # (246, 218, 170)
ACTIVE_CHECK_POSITION = (347, 1008)  # (255, 212, 176)


class TinctureStatus(Enum):
    ACTIVE = "ACTIVE"
    COOLDOWN = "COOLDOWN"
    INACTIVE = "INACTIVE"

count = 0

def def_tincture_status():
    time.sleep(0.05 + random.random() * 0.05)
    current_screen = Window.get_current_screen_window()
    if count == 1:
        Window.get_current_screen_window_to_file("out")
        pass
    print(current_screen[*ACTIVE_CHECK_POSITION])
    print(current_screen[*COOLDOWN_CHECK_POSITION])
    print()
    r1, g1, b1 = current_screen[*ACTIVE_CHECK_POSITION]
    if r1 > 200 and g1 > 200 and b1 > 50:   # == (252, 245, 72):
        return TinctureStatus.ACTIVE
    elif current_screen[*COOLDOWN_CHECK_POSITION] == (249, 215, 153):
        return TinctureStatus.COOLDOWN
    return TinctureStatus.INACTIVE


try:
    while True:
        if keyboard.is_pressed("6"):
            print("Выход по 6")
            break
        status = def_tincture_status()
        count += 1
        if status == TinctureStatus.INACTIVE:
            Window.enter_text_using_keyboard("12", interval=0.01)
finally:
    pass
