import cv2 as cv
import numpy as np

# Zemin 
background = np.zeros((250, 250), dtype=np.uint8)

circle = background.copy()
cv.circle(circle, center=(125, 125), radius=125, color=255, thickness=-1)

k_square = background.copy()
cv.rectangle(k_square, (25, 25), (225, 225), 255, -1)

govde = cv.bitwise_or(circle, k_square)


ucgen1_noktalar = np.array([
    [75, 125],  # Tepe noktası (y = 125)
    [45, 210],   # Sol Alt
    [125, 210]  # Sağ Alt
], np.int32)


ucgen2_noktalar = np.array([
    [175, 125], # Tepe noktası (y = 125)
    [125, 210], # Sol Alt
    [205, 210]  # Sağ Alt
], np.int32)

ucgen_mask = np.ones((250, 250), dtype=np.uint8) * 255

#siyah ücgen cizimi
cv.fillPoly(ucgen_mask, [ucgen1_noktalar, ucgen2_noktalar], 0)


sonuc = cv.bitwise_and(govde, ucgen_mask)

cv.imshow("1 - Ana Govde (OR)", govde)
cv.imshow("ucgen",ucgen_mask)
cv.imshow("sonuc",sonuc)


cv.waitKey(0)
cv.destroyAllWindows()