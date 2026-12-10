import cv2 as cv
import numpy as np

# gorev=cv.imread("gizli_gorev.png",0)

# ret,thresh1=cv.threshold(gorev,0,255,cv.THRESH_BINARY)

kernel1=np.ones((3,3),np.uint8)
# opening=cv.morphologyEx(thresh1,cv.MORPH_OPEN,kernel1)

# cv.imshow("simple thresh",thresh1) 

balik=cv.imread("fishes.jpg")
blur=cv.medianBlur(balik,7)

hsv_balik=cv.cvtColor(blur,cv.COLOR_BGR2HSV)

lower_blue=np.array([100,75,75])
upper_blue=np.array([140,255,255])


mask=cv.inRange(hsv_balik,lower_blue,upper_blue)

opened_mask=cv.morphologyEx(mask,cv.MORPH_OPEN,kernel1)
closed_mask=cv.morphologyEx(opened_mask,cv.MORPH_CLOSE,kernel1)

counters,_=cv.findContours(closed_mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
kopya=balik.copy()
balik_sayisi=0
for kontur in counters:
    alan = cv.contourArea(kontur)
    
    
    if   alan>400:
        balik_sayisi+=1
        x, y, w, h = cv.boundingRect(kontur)

        cv.rectangle(kopya, (x, y), (x+w, y+h), (0, 255, 0), 2)

yazi = f"Toplam Balik Sayisi: {balik_sayisi}"
cv.putText(kopya, yazi, (20, 40), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
cv.imshow("tespit edilen balıklar",kopya)
cv.imshow("blur",blur)
cv.imshow("maske",mask)
cv.imshow("orjinal",balik)
cv.waitKey(0)
cv.destroyAllWindows()