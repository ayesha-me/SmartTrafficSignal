# ui.py
import cv2

def draw_ui(frame, state, counted_vehicles, red_time, red_start_time, current_time):

    # Traffic light box
    cv2.rectangle(frame, (30, 100), (90, 260), (60, 60, 60), -1)

    # Lights
    cv2.circle(frame, (60, 140), 20,
               (0, 0, 255) if state == "RED" else (60, 60, 60), -1)
    cv2.circle(frame, (60, 180), 20, (60, 60, 60), -1)
    cv2.circle(frame, (60, 220), 20,
               (0, 255, 0) if state == "GREEN" else (60, 60, 60), -1)

    # Text
    cv2.putText(frame, f"Vehicles Counted: {counted_vehicles}",
                (130, 40), cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 0, 0), 2)

    if state == "RED" and red_start_time:
        remaining = max(red_time - int(current_time - red_start_time), 0)
        cv2.putText(frame, f"RED - Time Left: {remaining}s",
                    (130, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 0, 255), 2)
    elif state == "GREEN":
        cv2.putText(frame, "GREEN - Vehicles Go",
                    (130, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 255, 0), 2)
    else:
        cv2.putText(frame, "RED - Counting Vehicles...",
                    (130, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 0, 255), 2)
