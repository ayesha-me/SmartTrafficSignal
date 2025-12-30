import cv2
import time

cap = cv2.VideoCapture(0)
bg_subtractor = cv2.createBackgroundSubtractorMOG2()

signal_state = "RED"
red_time = 0
red_start_time = time.time()
green_start_time = None

counted_vehicles = 0
count_done = False   # ensures counting happens ONLY ONCE

while True:
    ret, frame = cap.read()
    if not ret:
        break

    fg_mask = bg_subtractor.apply(frame)
    _, thresh = cv2.threshold(fg_mask, 200, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(
        thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    vehicle_count = 0
    for contour in contours:
        if cv2.contourArea(contour) < 800:
            continue
        vehicle_count += 1
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    current_time = time.time()

    # -------- RED STATE --------
    if signal_state == "RED":

        # count ONLY ONCE
        if not count_done:
            counted_vehicles = vehicle_count

            # Decide RED time based on count
            if counted_vehicles <= 2:
                red_time = 10
            elif counted_vehicles <= 5:
                red_time = 25
            else:
                red_time = 50   # example: 10 vehicles → 50 sec

            red_start_time = current_time
            count_done = True

        elapsed_red = int(current_time - red_start_time)
        remaining_red = red_time - elapsed_red

        if remaining_red <= 0:
            signal_state = "GREEN"
            green_start_time = current_time

    # -------- GREEN STATE --------
    elif signal_state == "GREEN":
        # GREEN stays for fixed 10 seconds
        if int(current_time - green_start_time) >= 10:
            signal_state = "RED"
            count_done = False   # allow fresh counting again

    # -------- DISPLAY --------
    cv2.putText(frame, f"Vehicles Counted: {counted_vehicles}",
                (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    if signal_state == "RED":
        remaining_red = max(red_time - int(current_time - red_start_time), 0)
        cv2.putText(frame, f"RED - Time Left: {remaining_red}s",
                    (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 0, 255), 2)
    else:
        cv2.putText(frame, "GREEN - Vehicles Go",
                    (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 255, 0), 2)

    cv2.imshow("Smart Traffic Signal (RED-Time Based)", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
