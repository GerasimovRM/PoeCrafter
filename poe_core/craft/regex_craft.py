import time

import pyautogui

from poe_core.craft.abstract_craft import AbstractCraft
from poe_core.positions import REGEX_LINE_EDIT_POSITION, CRAFT_KOSTIL_POSITION, ACCEPT_CRAFT_COLOR, \
    ALTERATION_ORB_POSITION, CRAFT_POSITION
from poe_core.regex_filter import RegexFilter
from poe_core.window import Window

import keyboard


class RegexCraft(AbstractCraft):
    def __init__(self, regex_filter: RegexFilter):
        self.regex_filter = regex_filter

    def run_craft(self, need_alt=False):
        # regex enter
        Window.mouse_left_click(REGEX_LINE_EDIT_POSITION)
        Window.enter_text_using_keyboard(self.regex_filter)
        # take alteration orb
        Window.mouse_right_click(ALTERATION_ORB_POSITION)
        pyautogui.keyDown("shift")
        Window.move_to_position(CRAFT_POSITION)
        try:
            while True:
                if keyboard.is_pressed("esc"):
                    print("Выход по ESC")
                    break

                Window.mouse_left_click()
                time.sleep(0.01)
                if need_alt:
                    pyautogui.keyDown("alt")
                    Window.mouse_left_click()
                    pyautogui.keyUp("alt")
                    time.sleep(0.01)
                current_screen = Window.get_current_screen_window()

                if current_screen[*CRAFT_KOSTIL_POSITION] == ACCEPT_CRAFT_COLOR:
                    print("Крафт завершён — нужный мод найден")
                    break
        finally:
            pyautogui.keyUp("shift")

