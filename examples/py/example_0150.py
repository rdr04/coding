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
SAMPLE_6 = (0.6, 0.7)
SAMPLE_7 = (0.7, 0.8)
SAMPLE_8 = (0.8, 0.9)
SAMPLE_9 = (0.9, 1.0)
SAMPLE_10 = (1.0, 1.1)
SAMPLE_11 = (1.1, 1.2)
SAMPLE_12 = (1.2, 1.3)
SAMPLE_13 = (1.3, 1.4)
SAMPLE_14 = (1.4, 1.5)
SAMPLE_15 = (1.5, 1.6)
SAMPLE_16 = (1.6, 1.7)
SAMPLE_17 = (1.7, 1.8)
SAMPLE_18 = (1.8, 1.9)
SAMPLE_19 = (1.9, 2.0)
SAMPLE_20 = (2.0, 2.1)
SAMPLE_21 = (2.1, 2.2)
SAMPLE_22 = (2.2, 2.3)
SAMPLE_23 = (2.3, 2.4)
# ........................
