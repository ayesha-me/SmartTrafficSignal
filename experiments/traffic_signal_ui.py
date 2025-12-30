import cv2
import time

cap = cv2.VideoCapture(0)
bg_subtractor = cv2.createBackgroundSubtractorMOG2()

signal_state = "RED"
red_time = 0
red_start_time = time.time()
green_start_time = None

counted_vehicles = 0
count_done = False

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
        if not count_done:
            counted_vehicles = vehicle_count

            # RED time logic (unchanged)
            red_time = max(10, min(counted_vehicles * 5, 60))

            red_start_time = current_time
            count_done = True

        if int(current_time - red_start_time) >= red_time:
            signal_state = "GREEN"
            green_start_time = current_time

    # -------- GREEN STATE --------
    elif signal_state == "GREEN":
        if int(current_time - green_start_time) >= 10:
            signal_state = "RED"
            count_done = False

    # -------- DRAW TRAFFIC LIGHT UI --------
    light_x = 60
    light_y = 120
    radius = 20

    # Light background
    cv2.rectangle(frame, (30, 80), (90, 200), (50, 50, 50), -1)

    # RED light
    red_color = (0, 0, 255) if signal_state == "RED" else (50, 50, 50)
    cv2.circle(frame, (light_x, light_y), radius, red_color, -1)

    # YELLOW light (inactive for now)
    cv2.circle(frame, (light_x, light_y + 40), radius, (50, 50, 50), -1)

    # GREEN light
    green_color = (0, 255, 0) if signal_state == "GREEN" else (50, 50, 50)
    cv2.circle(frame, (light_x, light_y + 80), radius, green_color, -1)

    # -------- TEXT INFO --------
    cv2.putText(frame, f"Vehicles Counted: {counted_vehicles}",
                (120, 40), cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 0, 0), 2)

    if signal_state == "RED":
        remaining = max(red_time - int(current_time - red_start_time), 0)
        cv2.putText(frame, f"RED - Time Left: {remaining}s",
                    (120, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 0, 255), 2)
    else:
        cv2.putText(frame, "GREEN - Vehicles Go",
                    (120, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 255, 0), 2)

    cv2.imshow("Smart Traffic Signal - UI Version", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

ca
