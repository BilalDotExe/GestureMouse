import math
import pyautogui
import time
from config import CLICK_THRESHOLD, DRAG_HOLD_TIME, DOUBLE_CLICK

pyautogui.PAUSE = 0

RELEASE_RATIO = 1.6   # fingers must open to CLICK_THRESHOLD * this to count as released
DRAG_GRACE = 0.15     # seconds before "drag" releases

_leftClick_state = "open"
_rightClick_state = "open"
_pinch_start = None
_lastClick_time = 0
_open_since = None

def _distance(p1, p2):
    return math.hypot(p1.x - p2.x, p1.y - p2.y)

def release_all():
    """Call this when the hand disappears, so a drag never gets stuck."""
    global _leftClick_state, _rightClick_state, _pinch_start, _open_since
    if _leftClick_state == "dragging":
        pyautogui.mouseUp()
        print("Released (hand lost)")
    _leftClick_state = "open"
    _rightClick_state = "open"
    _pinch_start = None
    _open_since = None

def clicks(hand):
    global _leftClick_state, _rightClick_state
    global _lastClick_time, _pinch_start, _open_since

    thumb = hand[4]
    index = hand[8]
    middle = hand[12]

    leftClick_distance = _distance(thumb, index)
    rightClick_distance = _distance(thumb, middle)

    now = time.monotonic()
    release_threshold = CLICK_THRESHOLD * RELEASE_RATIO

    # ==== For left click ====
    if _leftClick_state == "open":
        if leftClick_distance < CLICK_THRESHOLD:
            _pinch_start = now
            _open_since = None
            _leftClick_state = "pinched"

    else:  # "pinched" or "dragging"
        released = False

        if leftClick_distance > release_threshold:
            if _leftClick_state == "dragging":
                # drags need to stay open for a moment before releasing
                if _open_since is None:
                    _open_since = now
                released = (now - _open_since) >= DRAG_GRACE
            else:
                released = True   # normal clicks stay instant
        else:
            # still holding 
            _open_since = None
            if _leftClick_state == "pinched" and _pinch_start is not None:
                if now - _pinch_start > DRAG_HOLD_TIME:
                    pyautogui.mouseDown()
                    _leftClick_state = "dragging"
                    print("Dragging")

        if released:
            if _leftClick_state == "dragging":
                pyautogui.mouseUp()
                print("Released")
            else: 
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
            _open_since = None

    # ==== For right click ====
    if _rightClick_state == "open":
        if rightClick_distance < CLICK_THRESHOLD:
            pyautogui.rightClick()
            _rightClick_state = "pinched"
            print("Right Click")
    elif rightClick_distance > release_threshold:
        _rightClick_state = "open"