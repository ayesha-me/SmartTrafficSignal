# detector.py
import cv2
from config import CONTOUR_AREA_THRESHOLD

bg_subtractor = cv2.createBackgroundSubtractorMOG2()

def detect_vehicles(frame):
    fg_mask = bg_subtractor.apply(frame)
    _, thresh = cv2.threshold(fg_mask, 200, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(
        thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    count = 0
    boxes = []

    for contour in contours:
        if cv2.contourArea(contour) < CONTOUR_AREA_THRESHOLD:
            continue
        count += 1
        boxes.append(cv2.boundingRect(contour))

    return count, boxes

