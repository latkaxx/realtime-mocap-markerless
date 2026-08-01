import cv2
import time
from src.camera import Camera
from src.pose_detector import PoseDetector

def main():
    camera = Camera(camera_index=0)
    detector = PoseDetector(model_path="models/pose_landmarker_full.task")

    print("Tap 'q' to quit the camera feed.")

    try:
        while True:
            success, frame = camera.read_frame()
            if not success:
                print("Failed to read frame from camera. Exiting.")
                break

            timestamp_ms = int(time.time() * 1000)
            detection_result = detector.detect_pose(frame, timestamp_ms)

            landmarks = detection_result.pose_landmarks
            if landmarks and len(landmarks) > 0:
                person_landmarks = landmarks[0]
                for landmark in person_landmarks:
                    x = int(landmark.x * frame.shape[1])
                    y = int(landmark.y * frame.shape[0])
                    cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)
                    print(f"Landmark detected at: ({x}, {y})")

            cv2.imshow("Real-Time MoCap - Camera Stream", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("Quitting the camera feed.")
                break
    finally:
        camera.release()
        detector.close()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()