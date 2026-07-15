import cv2
import time

print("Testing MSMF without HW Acceleration...")
cap = cv2.VideoCapture(0, cv2.CAP_MSMF)
cap.set(cv2.CAP_PROP_HW_ACCELERATION, cv2.VIDEO_ACCELERATION_NONE)
print(f"isOpened: {cap.isOpened()}")

for i in range(3):
    ret, frame = cap.read()
    print(f"MSMF No-HW Frame {i}: ret={ret}")
    time.sleep(0.2)
cap.release()

print("\nTesting VFW backend...")
cap = cv2.VideoCapture(0, cv2.CAP_VFW)
print(f"isOpened: {cap.isOpened()}")

for i in range(3):
    ret, frame = cap.read()
    print(f"VFW Frame {i}: ret={ret}")
    time.sleep(0.2)
cap.release()
