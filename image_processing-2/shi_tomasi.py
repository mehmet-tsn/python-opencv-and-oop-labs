import cv2 as cv
import numpy as np

img = cv.imread("shi-tomasi.jpeg")

gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)

corners = cv.goodFeaturesToTrack(gray,maxCorners=100,qualityLevel=0.05,minDistance=10)
corners = corners.astype(int)

for corner in corners:
    x,y = corner.ravel() 
    cv.circle(img,(x,y),3,255,-1)

cv.imshow("img",img)

cv.waitKey(0)
cv.destroyAllWindows()