import cv2 as cv
import numpy as np

yazi=cv.imread("texts.png")
gray=cv.cvtColor(yazi,cv.COLOR_BGR2GRAY)
blur=cv.GaussianBlur(gray,(3,3),0)

_, thresh = cv.threshold(blur, 150, 255, cv.THRESH_BINARY_INV)


kernel = np.ones((1, 11), np.uint8)
dilated = cv.dilate(thresh, kernel, iterations=1)

def autoCanny(dilated,sigma=0.33):
    median=np.median(dilated)
    lower=int(max(0,(1.0-sigma)*median))
    upper=int(min(255,(1.0+sigma)*median))
    canny=cv.Canny(dilated,lower,upper)
    return canny

kenar=autoCanny(dilated)

contours, _ = cv.findContours(kenar, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

kelime_sayisi = 0
resim_alani = yazi.shape[0] * yazi.shape[1]

for cnt in contours:
    x, y, w, h = cv.boundingRect(cnt)
    kutu_alani = w * h
    
    # Tüm resmi kaplayan devasa dış çerçeveyi ve 
    # çok küçük gürültü noktalarını (virgül, nokta vb.) ele
    if kutu_alani < (resim_alani * 0.9) and w > 23 and h > 11:
        # Geçerli kelimelerin etrafına yeşil kutu çiz
        cv.rectangle(yazi, (x, y), (x + w, y + h), (0, 255, 0), 2)
        kelime_sayisi += 1

# Sonucu konsola yazdır
print(f"Toplam tespit edilen kelime sayısı: {kelime_sayisi}")

# Sonuçları ekranda göster
cv.imshow('Orijinal Canny Kenarlari', kenar)

cv.imshow('Bulunan Kelimeler', yazi)





cv.waitKey(0)
cv.destroyAllWindows()