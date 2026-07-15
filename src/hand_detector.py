import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from typing import List, Tuple, Any

class HandDetector:
    def __init__(self, mode=False, max_hands=1, detection_con=0.7, track_con=0.5):
        self.mode = mode
        self.max_hands = max_hands
        self.detection_con = float(detection_con)
        self.track_con = float(track_con)

        import os
        model_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'models', 'hand_landmarker.task'))
        
        with open(model_path, 'rb') as f:
            model_data = f.read()
            
        base_options = python.BaseOptions(model_asset_buffer=model_data)
        
        # Configure the options for HandLandmarker
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.IMAGE,
            num_hands=self.max_hands,
            min_hand_detection_confidence=self.detection_con,
            min_hand_presence_confidence=self.track_con,
            min_tracking_confidence=self.track_con)
            
        self.detector = vision.HandLandmarker.create_from_options(options)
        self.results = None

    def find_hands(self, img, draw=True):
        """Find hands in the image and optionally draw landmarks."""
        # MediaPipe expects RGB image
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Create MediaPipe Image object
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)
        
        # Process the image
        self.results = self.detector.detect(mp_image)

        if self.results and self.results.hand_landmarks and draw:
            self.draw_landmarks(img, self.results.hand_landmarks)
            
        return img

    def draw_landmarks(self, img, hand_landmarks_list):
        h, w, c = img.shape
        
        # Connections definition for drawing the hand skeleton
        connections = [
            (0, 1), (1, 2), (2, 3), (3, 4),        # Thumb
            (0, 5), (5, 6), (6, 7), (7, 8),        # Index
            (5, 9), (9, 10), (10, 11), (11, 12),   # Middle
            (9, 13), (13, 14), (14, 15), (15, 16), # Ring
            (13, 17), (0, 17), (17, 18), (18, 19), (19, 20) # Pinky
        ]
        
        for hand_landmarks in hand_landmarks_list:
            # Draw connections
            for connection in connections:
                idx1, idx2 = connection
                lm1 = hand_landmarks[idx1]
                lm2 = hand_landmarks[idx2]
                cx1, cy1 = int(lm1.x * w), int(lm1.y * h)
                cx2, cy2 = int(lm2.x * w), int(lm2.y * h)
                cv2.line(img, (cx1, cy1), (cx2, cy2), (255, 0, 0), 2)
                
            # Draw points
            for lm in hand_landmarks:
                cx, cy = int(lm.x * w), int(lm.y * h)
                cv2.circle(img, (cx, cy), 5, (0, 0, 255), cv2.FILLED)

    def find_position(self, img, hand_no=0) -> List[Tuple[int, int, int]]:
        """Return a list of hand landmark positions [id, cx, cy]."""
        lm_list = []
        if self.results and self.results.hand_landmarks:
            if len(self.results.hand_landmarks) > hand_no:
                my_hand = self.results.hand_landmarks[hand_no]
                h, w, c = img.shape
                for id, lm in enumerate(my_hand):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append((id, cx, cy))
        return lm_list

    def get_normalized_landmarks(self, hand_no=0) -> List[Any]:
        """Return raw normalized landmarks."""
        if self.results and self.results.hand_landmarks:
             if len(self.results.hand_landmarks) > hand_no:
                 return self.results.hand_landmarks[hand_no]
        return []
