import cv2 as cv
import matplotlib.pyplot as pyp

fig,axes=pyp.subplots(2,2,figsize=(10,8))

resim_bgr=cv.imread("overexpos.jpg")
resim_rgb=cv.cvtColor(resim_bgr,cv.COLOR_BGR2RGB)
# matplotlib resmi rgb olarak okur o yuzden ters cevırdık

r,g,b=cv.split(resim_rgb)

r_esit = cv.equalizeHist(r)
g_esit = cv.equalizeHist(g)
b_esit = cv.equalizeHist(b)

esitleme_rgb = cv.merge((r_esit, g_esit, b_esit))


axes[0,0].imshow(resim_rgb)
axes[0,0].set_title("orijinal")
axes[0,0].axis ('off')

axes[0,1].imshow(esitleme_rgb)
axes[0,1].set_title("esitlenmis")
axes[0,1].axis ('off')

axes[1,0].hist(r.ravel(), bins=256, range=(0,256), color='red', alpha=0.5, label='Kırmızı')
axes[1,0].hist(g.ravel(), bins=256, range=(0,256), color='green', alpha=0.5, label='Yeşil')
axes[1,0].hist(b.ravel(), bins=256, range=(0,256), color='blue', alpha=0.5, label='Mavi')
axes[1,0].set_title("Orijinal R-G-B Histogramları")
axes[1,0].set_xlim(0,255)
axes[1,0].legend()

axes[1,1].hist(r_esit.ravel(), bins=256, range=(0,256), color='red', alpha=0.5, label='Kırmızı')
axes[1,1].hist(g_esit.ravel(), bins=256, range=(0,256), color='green', alpha=0.5, label='Yeşil')
axes[1,1].hist(b_esit.ravel(), bins=256, range=(0,256), color='blue', alpha=0.5, label='Mavi')
axes[1,1].set_title("Esitlenmis R-G-B Histogramları")
axes[1,1].set_xlim(0,255)
axes[1,1].legend()

pyp.tight_layout()
pyp.show()

