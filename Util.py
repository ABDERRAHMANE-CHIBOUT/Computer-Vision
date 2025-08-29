import numpy as np
import cv2 as cv

def get_limits(color):

    c = np.uint8([[color]])
    hsvC = cv.cvtColor(c, cv.COLOR_BGR2HSV)
    h = hsvC[0][0][0]

    upperlimit = np.array([h + 10, 255, 255], dtype=np.uint8)
    lowerlimit = np.array([h - 10, 255, 255], dtype=np.uint8)

    return lowerlimit, upperlimit