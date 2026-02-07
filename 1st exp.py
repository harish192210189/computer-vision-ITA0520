import cv2

image = cv2.imread('D:\opencv\milk photo.jpeg')

if image is None:
    print("Error: Could not find the image file.")
else:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow('Grayscale Version', gray_image)
    cv2.imwrite('result_gray.jpg', gray_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
