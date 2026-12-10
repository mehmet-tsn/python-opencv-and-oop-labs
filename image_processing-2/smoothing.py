import cv2 as cv
import numpy as np

img = cv.imread("kurt.png")

img_averageBlur = cv.blur(img, (5,5))
img_GaussianBlur = cv.GaussianBlur(img, (5,5), 2)
img_MedianBlur = cv.medianBlur(img, 5)
img_BilateralFilter = cv.bilateralFilter(img, d=5, sigmaColor=75 , sigmaSpace=75)


cv.imshow("Orijinal Resim", img)
cv.imshow("Average Blur", img_averageBlur)
cv.imshow("Gaussian Blur", img_GaussianBlur)
cv.imshow("Median Blur", img_MedianBlur)
cv.imshow("Bilateral Filter", img_BilateralFilter)

cv.waitKey(0)
cv.destroyAllWindows()
