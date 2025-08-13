import pyautogui
import keyboard
import time

def tarefa():
    time.sleep(1)
    pyautogui.press("win")
    time.sleep(0.5)
    pyautogui.write("chrome")
    pyautogui.press("enter")
    time.sleep(1)
    pyautogui.write("https://imxandx.github.io/portfolio")
    pyautogui.press("enter")
    time.sleep(3)

keyboard.add_hotkey("ctrl+alt+a", tarefa)

keyboard.wait("esc")