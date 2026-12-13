from scipy.spatial import distance


def calculate_ear(eye_points):
    """
    eye_points should contain 6 points
    """

    A = distance.euclidean(
        eye_points[1],
        eye_points[5]
    )

    B = distance.euclidean(
        eye_points[2],
        eye_points[4]
    )

    C = distance.euclidean(
        eye_points[0],
        eye_points[3]
    )
    if C == 0:
        return 0.0

    ear = (A + B) / (2.0 * C)

    return ear