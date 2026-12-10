import cv2 as cv
import numpy as np 

def bos(x):
   pass

class img_process:
    def __init__(self):
        pass

    def tracbar(self):
     cv.namedWindow("Trackbar")  
     cv.resizeWindow("Trackbar",500,300)

     cv.createTrackbar("H Min", "Trackbar", 0, 179, bos)
     cv.createTrackbar("H Max", "Trackbar", 179, 179, bos)
     cv.createTrackbar("S Min", "Trackbar", 0, 255, bos)
     cv.createTrackbar("S Max", "Trackbar", 255, 255, bos)
     cv.createTrackbar("V Min", "Trackbar", 0, 255, bos)
     cv.createTrackbar("V Max", "Trackbar", 255, 255, bos)

    
         
    def islem_yap(self,görüntü):
     kopya=görüntü.copy() 
         
     hsv=cv.cvtColor(kopya,cv.COLOR_BGR2HSV)

     h_min = cv.getTrackbarPos("H Min", "Trackbar")
     h_max = cv.getTrackbarPos("H Max", "Trackbar")
     s_min = cv.getTrackbarPos("S Min", "Trackbar")
     s_max = cv.getTrackbarPos("S Max", "Trackbar")
     v_min = cv.getTrackbarPos("V Min", "Trackbar")
     v_max = cv.getTrackbarPos("V Max", "Trackbar")

     lower = np.array([h_min, s_min, v_min])
     upper = np.array([h_max, s_max, v_max])

     mask = cv.inRange(hsv, lower, upper)
     sonuc = cv.bitwise_and(kopya, kopya, mask=mask)
     return mask,sonuc


kamera=cv.VideoCapture(0)

islemci=img_process()

islemci.tracbar()

while True:
    ret,görüntü=kamera.read()
    mask,sonuc=islemci.islem_yap(görüntü)
    cv.imshow("sonuc",sonuc)
    cv.imshow("maske",mask) 
    cv.imshow("orijinal",görüntü)
    if cv.waitKey(20) &  0xFF== 27:
        break


kamera.release()
cv.destroyAllWindows()






