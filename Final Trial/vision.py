import cv2
import numpy as np

def detect_walls(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)

    lines = cv2.HoughLinesP(edges, 1, np.pi/180, 100, minLineLength=100)

    if lines is not None:
        return True
    return False


def detect_path(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5,5), 0)

    _, thresh = cv2.threshold(blur, 120, 255, cv2.THRESH_BINARY)

    # Assume white region = free path
    white_pixels = cv2.countNonZero(thresh)
    total_pixels = frame.shape[0] * frame.shape[1]

    if white_pixels > total_pixels * 0.4:
        return "clear"
    else:
        return "blocked"