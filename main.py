# main.py
import cv2
import time

from camera import get_camera
from detector import detect_vehicles
from signal_logic import TrafficSignal
from ui import draw_ui

cap = get_camera()
signal = TrafficSignal()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    current_time = time.time()

    vehicle_count, boxes = detect_vehicles(frame)

    for (x, y, w, h) in boxes:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    state = signal.update(vehicle_count, current_time)

    draw_ui(
        frame,
        state,
        signal.counted_vehicles,
        signal.red_time,
        signal.red_start_time,
        current_time
    )

    cv2.imshow("Smart Traffic Signal - Modular", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

