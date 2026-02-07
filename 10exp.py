import cv2

img = cv2.imread("image.jpeg")

rot_90 = cv2.flip(img, 1)   # horizontal flip

cv2.imshow("90-degree Y-axis Rotation", rot_90)
cv2.waitKey(0)
cv2.destroyAllWindows()
