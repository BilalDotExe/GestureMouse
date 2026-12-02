import threading, time, math
import pyautogui
import numpy as np
from config import SCREEN_W, SCREEN_H, CURSOR_CROP_X, CURSOR_CROP_Y

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

TICK = 1 / 120     # cursor update rate
TAU = 0.08        # seconds; smaller = snappier, larger = smoother

_target = None
_lock = threading.Lock()

def move_cursor(norm_x, norm_y):
    global _target
    sx = float(np.interp(norm_x, CURSOR_CROP_X, [0, SCREEN_W]))
    sy = float(np.interp(norm_y, CURSOR_CROP_Y, [0, SCREEN_H]))
    with _lock:
        _target = (sx, sy)

def release_cursor():
    global _target
    with _lock:
        _target = None

def _loop():
    x = y = None
    last = time.perf_counter()
    last_sent = None
    while True:
        time.sleep(TICK)
        now = time.perf_counter()
        dt, last = now - last, now
        with _lock:
            t = _target
        if t is None:
            x = y = None          # no hand: stop touching the mouse
            continue
        if x is None:
            x, y = pyautogui.position()   
        a = 1 - math.exp(-dt / TAU)
        x += a * (t[0] - x)
        y += a * (t[1] - y)
        pos = (int(x), int(y))
        if pos != last_sent:      # only send a move when the position changed
            pyautogui.moveTo(*pos)
            last_sent = pos

threading.Thread(target=_loop, daemon=True).start()