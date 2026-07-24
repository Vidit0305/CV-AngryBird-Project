import cv2
import pyautogui
import sys
import numpy as np
import imageio
from config import config
from src.camera import Camera
from src.hand_detector import HandDetector
from src.gesture_detector import GestureDetector
from src.mouse_controller import MouseController
from src.fps import FPS
from src.calibration import Calibration
from src.utils import map_value

def main():
    print("Starting AI Gesture Controlled Angry Birds...")
    
    # Initialize components
    try:
        camera = Camera(config.CAMERA_INDEX, config.CAMERA_WIDTH, config.CAMERA_HEIGHT)
    except RuntimeError as e:
        print(f"Error: {e}")
        sys.exit(1)

    # Get actual screen resolution
    screen_width, screen_height = pyautogui.size()
    print(f"Detected screen resolution: {screen_width}x{screen_height}")

    hand_detector = HandDetector(
        max_hands=config.MAX_NUM_HANDS,
        detection_con=config.MIN_DETECTION_CONFIDENCE,
        track_con=config.MIN_TRACKING_CONFIDENCE
    )
    
    gesture_detector = GestureDetector(pinch_threshold=config.PINCH_DISTANCE_THRESHOLD)
    mouse_controller = MouseController(screen_width, screen_height, smoothing_factor=config.MOUSE_SMOOTHING_FACTOR)
    fps_counter = FPS()
    calibration = Calibration()

    # Toggles
    show_landmarks = True
    show_fps = False
    is_fullscreen = False  # Start in half-screen by default so it doesn't block the game

    # Setup Window
    cv2.namedWindow("AI Gesture Controlled Angry Birds", cv2.WINDOW_NORMAL)
    
    if is_fullscreen:
        cv2.setWindowProperty("AI Gesture Controlled Angry Birds", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    else:
        # Set to exactly half screen and move to the right side
        cv2.resizeWindow("AI Gesture Controlled Angry Birds", screen_width // 2, screen_height)
        cv2.moveWindow("AI Gesture Controlled Angry Birds", screen_width // 2, 0)
        
    cv2.setWindowProperty("AI Gesture Controlled Angry Birds", cv2.WND_PROP_TOPMOST, 1)

    print("Controls:")
    print("  Q: Quit")
    print("  C: Start Calibration")
    print("  R: Reset Calibration")
    print("  H: Toggle Hand Landmarks")
    print("  F: Toggle FPS")
    print("  M: Toggle Full Screen / Half Screen")
    print("  V: Toggle Video Recording")

    # Video Recording Setup
    out_video = None
    is_recording = False

    try:
        retry_count = 0
        while True:
            success, img = camera.read()
            if not success:
                retry_count += 1
                if retry_count > 30: # Wait up to 3 seconds for camera to initialize
                    print("Failed to grab frame from camera after multiple attempts. Is your webcam being used by another app?")
                    break
                import time
                time.sleep(0.1)
                continue
            
            retry_count = 0

            h, w, _ = img.shape
            
            # Active frame area for mapping
            # This is the rectangle in the webcam frame that maps to the full screen
            rect_start_x = config.FRAME_REDUCTION
            rect_start_y = config.FRAME_REDUCTION
            rect_end_x = w - config.FRAME_REDUCTION
            rect_end_y = h - config.FRAME_REDUCTION
            
            # Draw active area rectangle (Removed as per request)
            # cv2.rectangle(img, (rect_start_x, rect_start_y), (rect_end_x, rect_end_y), config.COLOR_BOUNDING_BOX, 2)

            # Process Hands
            img = hand_detector.find_hands(img, draw=show_landmarks)
            lm_list = hand_detector.find_position(img)
            normalized_lms = hand_detector.get_normalized_landmarks()

            if lm_list and normalized_lms:
                # We use the index finger tip (landmark 8) for cursor positioning
                index_x, index_y = lm_list[8][1], lm_list[8][2]
                
                # Check for pinch gesture
                is_pinching = gesture_detector.is_pinching(normalized_lms)
                pinch_dist = gesture_detector.get_pinch_distance(normalized_lms)

                # Map index finger coordinates to screen coordinates
                # We clamp the mapped value so the mouse doesn't jump outside the screen
                screen_x = map_value(index_x, rect_start_x, rect_end_x, 0, screen_width)
                screen_y = map_value(index_y, rect_start_y, rect_end_y, 0, screen_height)

                # Handle Calibration
                if calibration.is_calibrating and is_pinching:
                    calibration.set_reference_point(screen_x, screen_y)

                # Move Mouse
                mouse_controller.move(screen_x, screen_y)

                # Handle Mouse Clicks based on Pinch
                if is_pinching:
                    mouse_controller.press()
                    gesture_text = "Pinch (Drag)"
                    # Draw circle between thumb and index when pinching
                    thumb_x, thumb_y = lm_list[4][1], lm_list[4][2]
                    cx, cy = (thumb_x + index_x) // 2, (thumb_y + index_y) // 2
                    cv2.circle(img, (cx, cy), 10, config.COLOR_PINCH, cv2.FILLED)
                else:
                    mouse_controller.release()
                    gesture_text = "Open Palm (Hover)"

                # Visualization details
                cv2.circle(img, (index_x, index_y), 15, config.COLOR_CURSOR, cv2.FILLED)
                # cv2.putText(img, gesture_text, (10, 110), cv2.FONT_HERSHEY_PLAIN, 2, config.COLOR_TEXT, 2)
                # cv2.putText(img, f"Pinch Dist: {pinch_dist:.3f}", (10, 140), cv2.FONT_HERSHEY_PLAIN, 2, config.COLOR_TEXT, 2)
                
            else:
                # Hand lost, release mouse for safety
                mouse_controller.release()
                # cv2.putText(img, "Hand Lost", (10, 110), cv2.FONT_HERSHEY_PLAIN, 2, config.COLOR_PINCH, 2)

            # Draw FPS
            fps = fps_counter.update()
            if show_fps:
                cv2.putText(img, f"FPS: {fps}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, config.COLOR_TEXT, 2)

            # Draw Calibration status
            # if calibration.is_calibrating:
            #     cv2.putText(img, "CALIBRATING - PINCH TO SET", (w//2 - 200, 50), cv2.FONT_HERSHEY_PLAIN, 2, config.COLOR_PINCH, 2)
            # elif calibration.get_reference():
            #     cv2.putText(img, "Calibrated", (w - 200, 50), cv2.FONT_HERSHEY_PLAIN, 2, config.COLOR_TEXT, 2)

            if is_recording and out_video is not None:
                try:
                    # Capture the screen (returns PIL Image)
                    screen_img = pyautogui.screenshot()
                    screen_frame = np.array(screen_img) # This is RGB
                    
                    actual_h, actual_w = screen_frame.shape[:2]
                    
                    # Convert the camera frame to RGB for video writing
                    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                    
                    # Create Picture-in-Picture (PiP) from the camera
                    pip_w = int(actual_w * 0.2) # 20% of screen width
                    pip_h = int((pip_w / w) * h)
                    pip_img = cv2.resize(img_rgb, (pip_w, pip_h))
                    
                    # Overlay PiP on bottom-right corner of screen
                    margin = 20
                    start_y = actual_h - pip_h - margin
                    start_x = actual_w - pip_w - margin
                    
                    # Draw a white border around PiP
                    cv2.rectangle(screen_frame, (start_x - 2, start_y - 2), 
                                  (start_x + pip_w + 2, start_y + pip_h + 2), (255, 255, 255), 2)
                                  
                    screen_frame[start_y:start_y+pip_h, start_x:start_x+pip_w] = pip_img
                    
                    # Add a red REC indicator on the final recorded video
                    cv2.circle(screen_frame, (actual_w - 50, 50), 15, (255, 0, 0), cv2.FILLED) # Red in RGB
                    cv2.putText(screen_frame, "REC", (actual_w - 120, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 3)

                    # Write the combined frame to the video
                    out_video.append_data(screen_frame)
                    
                except Exception as e:
                    print(f"Recording error: {e}")

                # Add a red recording indicator to the displayed camera window as well
                cv2.circle(img, (w - 30, 30), 10, (0, 0, 255), cv2.FILLED)
                cv2.putText(img, "REC", (w - 80, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

            cv2.imshow("AI Gesture Controlled Angry Birds", img)

            # Keyboard Input Handling
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('c'):
                calibration.start_calibration()
            elif key == ord('r'):
                calibration.reset()
            elif key == ord('h'):
                show_landmarks = not show_landmarks
            elif key == ord('f'):
                show_fps = not show_fps
            elif key == ord('m'):
                is_fullscreen = not is_fullscreen
                if is_fullscreen:
                    cv2.setWindowProperty("AI Gesture Controlled Angry Birds", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
                else:
                    cv2.setWindowProperty("AI Gesture Controlled Angry Birds", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_NORMAL)
                    cv2.resizeWindow("AI Gesture Controlled Angry Birds", screen_width // 2, screen_height)
                    cv2.moveWindow("AI Gesture Controlled Angry Birds", screen_width // 2, 0)
                cv2.setWindowProperty("AI Gesture Controlled Angry Birds", cv2.WND_PROP_TOPMOST, 1)
            elif key == ord('v'):
                is_recording = not is_recording
                if is_recording:
                    # Using imageio with libx264 ensures H.264 mp4 which works everywhere (WhatsApp, Canva)
                    # It will automatically adapt to the screen resolution on the first frame
                    out_video = imageio.get_writer('gesture_recording.mp4', fps=15, codec='libx264', macro_block_size=None)
                    print("Recording started. Saving to 'gesture_recording.mp4' (Screen + Camera)")
                else:
                    if out_video is not None:
                        out_video.close()
                        out_video = None
                    print("Recording stopped.")

    except KeyboardInterrupt:
        print("Interrupted by user.")
    finally:
        # Graceful exit
        if out_video is not None:
            try:
                out_video.close()
            except:
                pass
        mouse_controller.release()
        camera.release()
        cv2.destroyAllWindows()
        print("Application closed.")

if __name__ == "__main__":
    main()
