import cv2

class Camera:
    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.capture = cv2.VideoCapture(self.camera_index)

        #auto exposure settings for better visibility in different lighting conditions
        self.capture.set(cv2.CAP_PROP_AUTO_EXPOSURE, 1)
        self.capture.set(cv2.CAP_PROP_EXPOSURE, 0.1)

        if not self.capture.isOpened():
            raise RuntimeError(f"Failed to open camera with index {self.camera_index}.")

    def read_frame(self):
        success, frame = self.capture.read()
        if not success:
            raise RuntimeError("Failed to read frame from camera.")
        return True, frame

    def release(self):
        self.capture.release()