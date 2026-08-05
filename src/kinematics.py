import numpy as np

class Kinematics:
    @staticmethod
    def calculate_2d_angle(a, b, c) -> float:
        a = np.array([a[0], a[1]])
        b = np.array([b[0], b[1]])
        c = np.array([c[0], c[1]])

        v_ba = a - b
        v_bc = c - b

        radians = np.arctan2(v_bc[1], v_bc[0]) - np.arctan2(v_ba[1], v_ba[0])
        angle = np.abs(radians * 180.0 / np.pi)

        if angle > 180.0:
            angle = 360.0 - angle

        return angle

    @staticmethod
    def calculate_3d_angle(a, b, c) -> float:
        a = np.array([a[0], a[1], a[2]])
        b = np.array([b[0], b[1], b[2]])
        c = np.array([c[0], c[1], c[2]])

        v_ba = a - b
        v_bc = c - b

        dot_product = np.dot(v_ba, v_bc)
        norm_ba = np.linalg.norm(v_ba)
        norm_bc = np.linalg.norm(v_bc)

        if norm_ba == 0 or norm_bc == 0:
            return 0.0

        cos_theta = dot_product / (norm_ba * norm_bc)
        angle_rad = np.arccos(np.clip(cos_theta, -1.0, 1.0))
        angle_deg = np.degrees(angle_rad)

        return angle_deg

