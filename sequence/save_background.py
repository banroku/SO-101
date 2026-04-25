# save_background.py
import cv2

CAMERA_INDEX = 1
OUT_PATH = "patterns/background_default.png"

cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)

for _ in range(10):
    ret, frame = cap.read()

ret, frame = cap.read()
if ret:
    cv2.imwrite(OUT_PATH, frame)
    print(f"saved: {OUT_PATH}")
else:
    print("failed")

cap.release()