import os
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

class PoseDetector:
    def __init__(self, model_path: str = "models/pose_landmarker_full.task"):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found at {model_path}. Please ensure the model is downloaded and placed in the correct directory.")
        
        self.model_path = model_path
        self.base_options = python.BaseOptions(model_asset_path=self.model_path)
        self.options = vision.PoseLandmarkerOptions(base_options=self.base_options, running_mode=vision.RunningMode.VIDEO)
        self.pose_landmarker = vision.PoseLandmarker.create_from_options(self.options)

    def detect_pose(self, frame, timestamp_ms: int):
        if frame is None:
            raise ValueError("Input frame is None. Please provide a valid image frame.")
    
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        detection_result = self.pose_landmarker.detect_for_video(mp_image, timestamp_ms)
        return detection_result

    def close(self):
        self.pose_landmarker.close()