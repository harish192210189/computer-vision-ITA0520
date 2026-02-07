import cv2

img = cv2.imread("image.jpeg")

# Resize smaller (50%)
small = cv2.resize(img, None, fx=0.5, fy=0.5)

# Resize bigger (200%)
big = cv2.resize(img, None, fx=2, fy=2)

cv2.imshow("Original", img)
cv2.imshow("Small Size", small)
cv2.imshow("Big Size", big)

cv2.waitKey(0)
cv2.destroyAllWindows()
