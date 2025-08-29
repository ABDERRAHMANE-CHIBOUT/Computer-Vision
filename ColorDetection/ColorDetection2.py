import cv2 as cv
import numpy as np

cam = cv.VideoCapture(0)
while True:
    ret, frame = cam.read()
    if not ret:
        break

    hsv_frame = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

    # Lower red range
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])
    mask1 = cv.inRange(hsv_frame, lower_red1, upper_red1)

    # Upper red range
    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([179, 255, 255])
    mask2 = cv.inRange(hsv_frame, lower_red2, upper_red2)

    # Combine masks
    mask = cv.bitwise_or(mask1, mask2)

    # Find contours
    contours, _ = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        x, y, w, h = cv.boundingRect(cnt)
        if cv.contourArea(cnt) > 500:  # Filter small areas
            cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv.imshow("Frame", frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv.destroyAllWindows()