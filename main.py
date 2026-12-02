from config import *
import cv2
import mediapipe as mp
import time
import numpy as np
from hud import draw_skeleton, draw_finger_ids, draw_hand_label
from cursor import move_cursor, release_cursor
from gestures import clicks, release_all
from LMsmoother import reset_smoothing, smooth_landmarks

latest_result = None
last_timestamp_ms = -1
show_camera = True

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode



def print_result(result, output_image=None, timestamp_ms=None):
    global latest_result
    latest_result = result

# options
options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path=MODEL_PATH
    ),
    running_mode=VisionRunningMode.LIVE_STREAM,
    num_hands=NUM_HANDS,
    min_hand_detection_confidence=MIN_DETECTION_CONFIDENCE,
    min_hand_presence_confidence=MIN_PRESENCE_CONFIDENCE,
    min_tracking_confidence=MIN_TRACKING_CONFIDENCE,
    result_callback=print_result
)

detector = HandLandmarker.create_from_options(options)

# ================= Opens Webcam ===================
cap = cv2.VideoCapture(1)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
cap.set(cv2.CAP_PROP_FPS, 30)  

try:
    # while loop
    
    overlay_layer = None
    camera_layer = None

    while True:
        
        ret, frame = cap.read()
        if not ret:
            break

        if camera_layer is None or camera_layer.shape != frame.shape:
            camera_layer = np.empty_like(frame)
            overlay_layer = np.zeros_like(frame)
            background_layer = np.zeros_like(frame)

        assert camera_layer is not None
        assert overlay_layer is not None

        frame = cv2.flip(frame, 1)
        np.copyto(camera_layer, frame)
        overlay_layer[:] = 0  
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=np.ascontiguousarray(frame)
        )

        timestamp_ms = time.monotonic_ns() // 1_000_000
        if timestamp_ms <= last_timestamp_ms:
            timestamp_ms = last_timestamp_ms + 1
        last_timestamp_ms = timestamp_ms

        detector.detect_async(mp_image, timestamp_ms)

        
        if latest_result and latest_result.hand_landmarks:
            h, w, _ = frame.shape

            for hand, handedness in zip(latest_result.hand_landmarks, latest_result.handedness):
                if not handedness:
                    continue
                
                hand = smooth_landmarks(hand)
        # ========= Drawing Wrist ===================
                wrist = hand[0]
                detected_label = handedness[0].category_name

                hand_label = "Left" if detected_label == "Right" else "Right"
                
                label_x = int(wrist.x * w)
                label_y = int(wrist.y * h) - 20

                draw_hand_label(overlay_layer, hand_label, label_x, label_y)
                
                   
        # ============== Drawing skeleton ===================
                draw_skeleton(overlay_layer, hand, w, h)
                draw_finger_ids(overlay_layer, hand, w, h)

        # ============== Cursor ======================
                index_knuckle = hand[5]
                move_cursor(index_knuckle.x, index_knuckle.y)
                clicks(hand)
        else:
            reset_smoothing()
            release_cursor()
            release_all()

        # toggleable camera
        base_layer = camera_layer if show_camera else background_layer
        display = cv2.add(base_layer, overlay_layer)
        cv2.imshow("GestureMouse", display)

        key = cv2.waitKey(1) & 0xFF 
        if key == ord("q"):
            break
        if key == ord("v"):
            show_camera = not show_camera

finally:
    cap.release()
    cv2.destroyAllWindows()
    detector.close()
