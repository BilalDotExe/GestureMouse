import pyautogui

# Camera
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# MediaPipe
NUM_HANDS = 1
MIN_DETECTION_CONFIDENCE = 0.55
MIN_PRESENCE_CONFIDENCE = 0.42
MIN_TRACKING_CONFIDENCE = 0.47
MODEL_PATH = "models/hand_landmarker.task"

# Screen Size
SCREEN_W, SCREEN_H = pyautogui.size()

# Cursor clamping
CURSOR_CROP_X = (0.3, 0.7)
CURSOR_CROP_Y = (0.3, 0.7)

# Mouse movement smoothing  (0 = frozen, 1 = raw)
SMOOTH_FACTOR = 0.28

# Mouse Controls 
CLICK_THRESHOLD = 0.045
DRAG_HOLD_TIME = 0.41   # seconds
DOUBLE_CLICK = 0.38     # seconds