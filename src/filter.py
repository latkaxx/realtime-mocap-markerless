import numpy as np

class EMAFilter:
    def __init__(self, alpha: float = 0.3):
        if not (0 < alpha < 1):
            raise ValueError("Alpha must be between 0 and 1.")

        self.alpha = alpha
        self.state = None

    def filter(self, value: float) -> float:
        if self.state is None:
            self.state = np.array(value, dtype=float) if isinstance(value, (list, tuple, np.ndarray)) else float(value)
            return value

        if isinstance(value, (list, tuple, np.ndarray)):
            value = np.array(value, dtype=float)
            self.state = self.alpha * value + (1 - self.alpha) * self.state
            return self.state
        else:
            self.state = self.alpha * float(value) + (1 - self.alpha) * self.state
            return float(self.state)

    def reset(self):
        self.state = None