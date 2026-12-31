# packages: pyautogui python-xlib
# task: automate mouse and keyboard
import os
import sys

if not os.environ.get("DISPLAY"):
    from unittest.mock import MagicMock
    pyautogui = MagicMock()
    pyautogui.size.return_value = (1920, 1080)
    pyautogui.position.return_value = (0, 0)
    print("no display found, running in dry-run mode", file=sys.stderr)
else:
    import pyautogui

    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.2

width, height = pyautogui.size()
print("screen:", width, height)


def draw_square(side):
    pyautogui.moveTo(width // 2, height // 2, duration=0.3)
    for dx, dy in [(side, 0), (0, side), (-side, 0), (0, -side)]:
        pyautogui.drag(dx, dy, duration=0.2, button="left")


def type_message(text):
    pyautogui.click(width // 2, height // 2)
    pyautogui.write(text, interval=0.05)
    pyautogui.press("enter")
    pyautogui.hotkey("ctrl", "a")
    pyautogui.hotkey("ctrl", "c")


draw_square(200)
type_message("Hello from automation")
image = pyautogui.screenshot(region=(0, 0, 300, 200))
image.save("shot.png")
pyautogui.scroll(-500)
print("position:", pyautogui.position())
print("done")
