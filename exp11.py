import cv2

img = cv2.imread("image.jpeg")

rot_180 = cv2.flip(img, -1)   
cv2.imshow("180-degree Rotation Y-axis", rot_180)
cv2.waitKey(0)
cv2.destroyAllWindows()
