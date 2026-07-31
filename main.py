from src.camera import Camera
import cv2

def main():
    camera = Camera(camera_index=0)
    print("Tap 'q' to quit the camera feed.")
    try:
        while True:
            success, frame = camera.read_frame()
            if not success:
                break
            cv2.imshow("Real-Time MoCap - Camera Stream", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("Quitting the camera feed.")
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()