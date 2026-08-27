LANDMARK_SMOOTH = 0.6  # Between 0 and 1. Lower is smoother

_smoothed = None

class _LM:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

def reset_smoothing():
    global _smoothed
    _smoothed = None

def smooth_landmarks(hand):
    global _smoothed

    if _smoothed is None:
        _smoothed = [(lm.x, lm.y, lm.z) for lm in hand]

    for i, lm in enumerate(hand):
        px, py, pz = _smoothed[i]
        sx = px + LANDMARK_SMOOTH * (lm.x - px)
        sy = py + LANDMARK_SMOOTH * (lm.y - py)
        sz = pz + LANDMARK_SMOOTH * (lm.z - pz)
        _smoothed[i] = (sx, sy, sz)

    return [_LM(x, y, z) for x, y, z in _smoothed]
