import cv2
import time

# -------------------- CAMERA & BACKGROUND --------------------
cap = cv2.VideoCapture(0)
bg_subtractor = cv2.createBackgroundSubtractorMOG2()

# -------------------- SIGNAL STATE --------------------
signal_state = "RED"

red_time = 0
red_start_time = None
green_start_time = None

# -------------------- COUNTING STABILITY --------------------
count_buffer = []
count_start_time = None
COUNT_DURATION = 3  # seconds to collect average
count_done = False
counted_vehicles = 0

# -------------------- MAIN LOOP --------------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    current_time = time.time()

    # -------- VEHICLE DETECTION --------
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

    # -------------------- RED STATE --------------------
    if signal_state == "RED":

        # Start averaging window
        if count_start_time is None:
            count_start_time = current_time
            count_buffer = []

        # Collect counts for first few seconds
        if current_time - count_start_time <= COUNT_DURATION:
            count_buffer.append(vehicle_count)

        else:
            # Lock average ONCE
            if not count_done:
                counted_vehicles = int(sum(count_buffer) / len(count_buffer))

                # RED time rule (simple & explainable)
                red_time = max(10, min(counted_vehicles * 5, 60))

                red_start_time = current_time
                count_done = True

        # RED countdown
        if count_done:
            if int(current_time - red_start_time) >= red_time:
                signal_state = "GREEN"
                green_start_time = current_time

    # -------------------- GREEN STATE --------------------
    elif signal_state == "GREEN":
        if int(current_time - green_start_time) >= 10:
            signal_state = "RED"
            count_done = False
            count_start_time = None

    # -------------------- TRAFFIC LIGHT UI --------------------
    light_x = 60
    light_y = 140
    radius = 20

    # Light box
    cv2.rectangle(frame, (30, 100), (90, 260), (60, 60, 60), -1)

    # RED light
    red_color = (0, 0, 255) if signal_state == "RED" else (60, 60, 60)
    cv2.circle(frame, (light_x, light_y), radius, red_color, -1)

    # YELLOW (inactive)
    cv2.circle(frame, (light_x, light_y + 40), radius, (60, 60, 60), -1)

    # GREEN light
    green_color = (0, 255, 0) if signal_state == "GREEN" else (60, 60, 60)
    cv2.circle(frame, (light_x, light_y + 80), radius, green_color, -1)

    # -------------------- TEXT INFO --------------------
    cv2.putText(frame, f"Vehicles Counted: {counted_vehicles}",
                (130, 40), cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 0, 0), 2)

    if signal_state == "RED" and count_done:
        remaining = max(red_time - int(current_time - red_start_time), 0)
        cv2.putText(frame, f"RED - Time Left: {remaining}s",
                    (130, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 0, 255), 2)
    elif signal_state == "GREEN":
        cv2.putText(frame, "GREEN - Vehicles Go",
                    (130, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 255, 0), 2)
    else:
        cv2.putText(frame, "RED - Counting Vehicles...",
                    (130, 80), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 0, 255), 2)

    # -------------------- SHOW WINDOW --------------------
    cv2.imshow("Smart Traffic Signal (Major Project)", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# -------------------- CLEANUP --------------------
cap.release()
cv2.destroyAllWindows()
