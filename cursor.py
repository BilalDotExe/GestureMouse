import pyautogui
import numpy as np
from config import SCREEN_W, SCREEN_H, CURSOR_CROP_X, CURSOR_CROP_Y, SMOOTH_FACTOR


pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

_prevPOS_x = 0
_prevPOS_y = 0

def move_cursor(norm_x, norm_y):
    global _prevPOS_x, _prevPOS_y

    # mapping camera zone to screen pixels 
    screenX = int(np.interp(norm_x, CURSOR_CROP_X, [0,SCREEN_W]))
    screenY = int(np.interp(norm_y, CURSOR_CROP_Y, [0,SCREEN_H]))

    smoothX = int(_prevPOS_x + SMOOTH_FACTOR * (screenX - _prevPOS_x))
    smoothY = int(_prevPOS_y + SMOOTH_FACTOR * (screenY - _prevPOS_y))

    _prevPOS_x, _prevPOS_y = smoothX, smoothY

    # trigger movement
    pyautogui.moveTo(smoothX, smoothY)