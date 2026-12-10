import cv2 as cv
import numpy as np
def bos(x):
   pass

class img_process:
    def __init__(self,image):
        self.image=image
        

    def iyilestirme(self):
        img=self.image

        b,g,r=cv.split(img)
        zero=np.zeros_like(b)

       #burada float yapmadakı amaç çarpmada gelen 256 dan buyuk sayıları dogru almak yoksa cok daha eksık sayı gelır goruntu hatalı olur 
        b = b.astype(float)
        g = g.astype(float)
        r = r.astype(float)

        b_min=np.min(b)
        b_max=np.max(b)
        b1=((b - b_min) * (240 - b_min ) / (b_max - b_min)) + 10
        b1 = b1.astype(np.uint8) 

        g_min=np.min(g)
        g_max=np.max(g)
        g1=((g - g_min) * (240 - g_min ) / (g_max - g_min)) + 10
        g1 = g1.astype(np.uint8)

        r_min=np.min(r)
        r_max=np.max(r)
        r1=((r - r_min) * (240 - r_min ) / (r_max - r_min)) + 10
        r1 = r1.astype(np.uint8) 
       
        yeni_resim = cv.merge([b1, g1, r1])
        return yeni_resim 
    
    def tracbar(self,islenmis):
      cv.namedWindow("Trackbar")  
      cv.resizeWindow("Trackbar",500,300)

      cv.createTrackbar("H Min", "Trackbar", 0, 179, bos)
      cv.createTrackbar("H Max", "Trackbar", 179, 179, bos)
      cv.createTrackbar("S Min", "Trackbar", 0, 255, bos)
      cv.createTrackbar("S Max", "Trackbar", 255, 255, bos)
      cv.createTrackbar("V Min", "Trackbar", 0, 255, bos)
      cv.createTrackbar("V Max", "Trackbar", 255, 255, bos)

      while True:
         
         kopya=islenmis.copy()
         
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

         
           #retr_externala dıs ıskeletı alır  chaın approx sımple ilede hafızayı optimize edip daha az yer ile tutmayı saglar 
         konturlar,_=cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
         for kontur in konturlar:
             alan=cv.contourArea(kontur)

             if alan >1900:
                 x,y,w,h=cv.boundingRect(kontur)

                 cv.rectangle(kopya,(x,y),(x+w,y+h),(0,255,0),2)

                 cv.putText(kopya,"balik",(x,y-10),cv.FONT_HERSHEY_COMPLEX_SMALL, 1, (0, 255, 0), 2)

         cv.imshow("Maske", mask)
         cv.imshow("Sonuc", kopya)

         if cv.waitKey(1) & 0xFF == 27:
                break

      cv.destroyAllWindows()
         


img=cv.imread("balik.jpeg")

i=img_process(img)

islenmis=i.iyilestirme()

i.tracbar(islenmis)

cv.imshow("islenmis",islenmis)
cv.imshow("orjinal",img)
cv.waitKey(0)
cv.destroyAllWindows()