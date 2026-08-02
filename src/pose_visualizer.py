import cv2

POSE_CONNECTIONS = frozenset([(0, 1), (1, 2), (2, 3), (3, 7), (0, 4), (4, 5),
                              (5, 6), (6, 8), (9, 10), (11, 12), (11, 13),
                              (13, 15), (15, 17), (15, 19), (15, 21), (17, 19),
                              (12, 14), (14, 16), (16, 18), (16, 20), (16, 22),
                              (18, 20), (11, 23), (12, 24), (23, 24), (23, 25),
                              (24, 26), (25, 27), (26, 28), (27, 29), (28, 30),
                              (29, 31), (30, 32), (27, 31), (28, 32)]) #copied from documentation

class PoseVisualizer:
    def __init__(self, point_color=(0, 255, 0), line_color=(255, 0, 0), point_radius=5, line_thickness=1):
        self.connections = POSE_CONNECTIONS
        self.point_color = point_color
        self.line_color = line_color
        self.point_radius = point_radius
        self.line_thickness = line_thickness

    def draw_landmarks(self, frame, detection_result):
        landmarks = detection_result.pose_landmarks
        if not landmarks or len(landmarks) == 0:
            return frame
        elif landmarks and len(landmarks) > 0:
            person_landmarks = landmarks[0]
            points = []
            h, w, _ = frame.shape
            for landmark in person_landmarks:
                x = int(landmark.x * w)
                y = int(landmark.y * h)
                points.append((x, y))
        for start_idx, end_idx in self.connections:
            if start_idx < len(points) and end_idx < len(points):
                cv2.line(frame, points[start_idx], points[end_idx], self.line_color, self.line_thickness)
        for pt in points:
            cv2.circle(frame, pt, self.point_radius, self.point_color, -1)
        return frame
