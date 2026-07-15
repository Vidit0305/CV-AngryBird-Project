import cv2
import time

print("Testing camera 0 with MJPG...")
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
print(f"isOpened: {cap.isOpened()}")

for i in range(5):
    ret, frame = cap.read()
    print(f"Frame {i}: ret={ret}, frame={'None' if frame is None else frame.shape}")
    time.sleep(0.2)

cap.release()
