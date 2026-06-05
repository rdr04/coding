def euclidean_distance(left, right):
    if len(left) != len(right):
        raise ValueError("Feature vectors must have the same length")
    return sum((left_value - right_value) ** 2 for left_value, right_value in zip(left, right)) ** 0.5


def predict_nearest(samples, features):
    if not samples:
        raise ValueError("At least one labeled sample is required")
    nearest = min(samples, key=lambda sample: euclidean_distance(sample[0], features))
    return nearest[1]
SAMPLE_0 = (0.0, 0.1)
SAMPLE_1 = (0.1, 0.2)
SAMPLE_2 = (0.2, 0.3)
SAMPLE_3 = (0.3, 0.4)
SAMPLE_4 = (0.4, 0.5)
SAMPLE_5 = (0.5, 0.6)
# ............................
