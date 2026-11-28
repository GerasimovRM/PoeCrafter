import time

import pyautogui

from poe_core.craft.abstract_craft import AbstractCraft
from poe_core.positions import REGEX_LINE_EDIT_POSITION, CRAFT_KOSTIL_POSITION, ACCEPT_CRAFT_COLOR, \
    ALTERATION_ORB_POSITION, CRAFT_POSITION, CHAOS_ORB_POSITION
from poe_core.regex_filter import RegexFilter
from poe_core.window import Window

import keyboard


class RegexCraft(AbstractCraft):
    def __init__(self, regex_filter: RegexFilter):
        self.regex_filter = regex_filter

    def run_craft(self, need_aug=False, type="alt", delay=0.05):
        # regex enter
        Window.mouse_left_click(REGEX_LINE_EDIT_POSITION)
        Window.enter_text_using_keyboard(self.regex_filter)
        # take alteration orb
        if type == "alt":
            CURRENCY_POS = ALTERATION_ORB_POSITION
        elif type == "chaos":
            CURRENCY_POS = CHAOS_ORB_POSITION
        else:
            raise AttributeError(f"Can't find the correct type {type}")
        Window.mouse_right_click(CURRENCY_POS)
        pyautogui.keyDown("shift")
        Window.move_to_position(CRAFT_POSITION)
        try:
            while True:
                if keyboard.is_pressed("esc"):
                    print("Выход по ESC")
                    break

                Window.mouse_left_click()
                time.sleep(delay)
                if need_aug:
                    pyautogui.keyDown("alt")
                    Window.mouse_left_click()
                    pyautogui.keyUp("alt")
                    time.sleep(delay)
                current_screen = Window.get_current_screen_window()

                if current_screen[*CRAFT_KOSTIL_POSITION] == ACCEPT_CRAFT_COLOR:
                    print("Крафт завершён — нужный мод найден")
                    break
        finally:
            pyautogui.keyUp("shift")

