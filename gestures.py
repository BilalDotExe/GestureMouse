import math
import pyautogui
import time
from config import CLICK_THRESHOLD, DRAG_HOLD_TIME, DOUBLE_CLICK

pyautogui.PAUSE = 0

_leftClick_state  = "open"
_rightClick_state = "open"
_pinch_start = None
_lastClick_time = 0

def _distance(p1, p2):
    return math.hypot(p1.x - p2.x, p1.y - p2.y)

def clicks(hand):
    global _leftClick_state, _rightClick_state, _lastClick_time

    thumb = hand[4]
    index = hand[8]
    middle = hand[12]

    leftClick_distance = _distance(thumb, index)
    rightClick_distance = _distance(thumb, middle)

    # ==== For left click ====
    if leftClick_distance < CLICK_THRESHOLD:
        if _leftClick_state == "open":

            global _pinch_start
            _pinch_start = time.monotonic()
            _leftClick_state = "pinched"

        elif _leftClick_state == "pinched":
            if _pinch_start is not None:
                elapsed = time.monotonic() - _pinch_start
                if elapsed > DRAG_HOLD_TIME:
                    pyautogui.mouseDown()
                    _leftClick_state = "dragging"
                    print("Dragging")

       
    else:
        if _leftClick_state == "dragging":
            pyautogui.mouseUp()
            print("Released")

        elif _leftClick_state == "pinched":
            now = time.monotonic()
            if now - _lastClick_time < DOUBLE_CLICK:
                pyautogui.doubleClick()
                print("Double Click")
                _lastClick_time = 0
            else:
                pyautogui.click()
                print("Left Click")
                _lastClick_time = now
         
        _leftClick_state = "open"
        _pinch_start = None

    # ==== For right click ====
    if rightClick_distance < CLICK_THRESHOLD:
            if _rightClick_state == "open":
                pyautogui.rightClick()
                _rightClick_state = "pinched"
                print("Right Click")
    else:
        _rightClick_state = "open"