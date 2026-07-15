import cv2
import time

class Camera:
    def __init__(self, camera_index: int = 0, width: int = 1280, height: int = 720):
        # We will try the specified camera_index first, then 0, 1, 2...
        indices_to_try = [camera_index] + [i for i in range(5) if i != camera_index]
        
        self.cap = None
        
        for idx in indices_to_try:
            print(f"Trying camera index {idx}...")
            
            # Try both backends for this index
            for backend_name, backend in [("CAP_DSHOW", cv2.CAP_DSHOW), ("Default", cv2.CAP_ANY)]:
                print(f"  Testing backend: {backend_name}...")
                cap = cv2.VideoCapture(idx, backend)
                
                if cap.isOpened():
                    # We will NOT force a specific resolution (width/height). 
                    # Forcing unsupported resolutions (like 720p on a 480p native camera)
                    # causes the camera driver to silently fail and return empty frames.
                    
                    # Test if it actually returns frames
                    success = False
                    for _ in range(30): # Give it up to 3 seconds to warm up
                        success, img = cap.read()
                        if success and img is not None:
                            break
                        time.sleep(0.1)
                    
                    if success:
                        print(f"  -> Successfully connected to working camera at index {idx} via {backend_name}!")
                        self.cap = cap
                        break
                    else:
                        print(f"  -> Opened via {backend_name} but failed to provide frames.")
                        cap.release()
                else:
                    print(f"  -> Could not open via {backend_name}.")
            
            # If we successfully found a camera, break out of the index loop
            if self.cap is not None:
                break

        if self.cap is None or not self.cap.isOpened():
            raise RuntimeError("Could not find a working camera on any index! Please check if your webcam is connected, not used by another app, and allowed in Windows Privacy Settings.")

    def read(self):
        """Read a frame, flip it horizontally, and return success and frame."""
        success, img = self.cap.read()
        if success:
            # Flip horizontally for a mirror effect (more intuitive for tracking)
            img = cv2.flip(img, 1)
        return success, img

    def release(self):
        """Release the camera resource."""
        if self.cap and self.cap.isOpened():
            self.cap.release()
