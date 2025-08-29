import cv2 as cv
import numpy as np
from PIL import Image
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from Util import get_limits


red = [0, 0, 255]
cam = cv.VideoCapture(0)
while True:
    ret, frame = cam.read()
    if not ret:
        break

    hsv_frame = cv.cvtColor(frame, cv.COLOR_BGR2HSV)
    lower, upper = get_limits(red)
    mask = cv.inRange(hsv_frame, lower, upper)
    mask_ = Image.fromarray(mask)
    bbox = mask_.getbbox()
    if bbox:
        x1, y1, x2, y2 = bbox  # left, upper, right, lower
        cv.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

    cv.imshow("Frame", frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv.destroyAllWindows()
