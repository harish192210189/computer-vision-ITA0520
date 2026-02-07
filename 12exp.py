import cv2

img = cv2.imread("image.jpeg")

rot_270 = cv2.flip(img, 0)   # vertical flip

cv2.imshow("270-degree Y-axis Rotation", rot_270)
cv2.waitKey(0)
cv2.destroyAllWindows()
