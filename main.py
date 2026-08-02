import cv2
import time
from src.camera import Camera
from src.pose_detector import PoseDetector
from src.pose_visualizer import PoseVisualizer

def main():
    camera = Camera(camera_index=0)
    detector = PoseDetector(model_path="models/pose_landmarker_full.task")
    visualizer = PoseVisualizer()

    print("Tap 'q' to quit the camera feed.")

    try:
        while True:
            success, frame = camera.read_frame()
            if not success:
                print("Failed to read frame from camera. Exiting.")
                break

            timestamp_ms = int(time.time() * 1000)
            detection_result = detector.detect_pose(frame, timestamp_ms)

            frame = visualizer.draw_landmarks(frame, detection_result)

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