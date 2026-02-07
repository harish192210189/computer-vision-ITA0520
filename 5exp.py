import cv2
import numpy as np

img = cv2.imread("image.jpeg")

# Create blank image for histogram
hist_img = np.zeros((300, 256, 3), dtype=np.uint8)

colors = [(255,0,0), (0,255,0), (0,0,255)]  # B G R

for i, col in enumerate(colors):

    hist = cv2.calcHist([img], [i], None, [256], [0, 256])

    # Normalize histogram to fit the 300px height
    cv2.normalize(hist, hist, 0, 300, cv2.NORM_MINMAX)

    for x in range(1, 256):
        cv2.line(
            hist_img,
            (x-1, 300 - int(hist[x-1][0])),
            (x,   300 - int(hist[x][0])),
            col,
            1
        )

cv2.imshow("Color Histogram", hist_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
