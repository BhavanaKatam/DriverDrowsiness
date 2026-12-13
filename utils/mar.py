from scipy.spatial import distance


def calculate_mar(mouth_points):

    A = distance.euclidean(
        mouth_points[2],
        mouth_points[3]
    )

    B = distance.euclidean(
        mouth_points[4],
        mouth_points[5]
    )

    C = distance.euclidean(
        mouth_points[0],
        mouth_points[1]
    )
    if C == 0:
        return 0.0

    mar = (A + B) / (2.0 * C)

    return mar