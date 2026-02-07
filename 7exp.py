import cv2

cap = cv2.VideoCapture("video.mp4")  # or 0 for webcam

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Normal Video", frame)

    # Slow motion
    cv2.waitKey(60)   # slow (higher delay)

    # Fast motion
    # cv2.waitKey(1)  # fast (lower delay)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
