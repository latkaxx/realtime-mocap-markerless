import cv2
import time
from src.camera import Camera
from src.pose_detector import PoseDetector
from src.pose_visualizer import PoseVisualizer
from src.kinematics import Kinematics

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

            if detection_result.pose_landmarks and len(detection_result.pose_landmarks) > 0:
                landmarks = detection_result.pose_landmarks[0]

                wrist = (landmarks[16].x, landmarks[16].y)
                elbow = (landmarks[14].x, landmarks[14].y)
                shoulder = (landmarks[12].x, landmarks[12].y)

                angle = Kinematics.calculate_2d_angle(wrist, elbow, shoulder)

                cv2.putText(
                    frame, 
                    f"Right Elbow Angle: {angle:.1f} deg", 
                    (20, 40), 
                    cv2.FONT_HERSHEY_SIMPLEX, 
                    0.8, 
                    (0, 255, 0), 
                    2, 
                    cv2.LINE_AA
                )
                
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