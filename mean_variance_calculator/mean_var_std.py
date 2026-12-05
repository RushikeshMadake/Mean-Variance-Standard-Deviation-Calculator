import numpy as np


def calculate(numbers):
    """
    Calculate mean, variance, standard deviation, max, min, and sum
    for rows, columns, and the flattened 3x3 matrix.

    Output order:
      1. axis=1 (rows)
      2. axis=0 (columns)
      3. flattened matrix
    """
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(numbers).reshape(3, 3)

    return {
        "mean": [
            np.mean(matrix, axis=1).tolist(),
            np.mean(matrix, axis=0).tolist(),
            float(np.mean(matrix)),
        ],
        "variance": [
            np.var(matrix, axis=1).tolist(),
            np.var(matrix, axis=0).tolist(),
            float(np.var(matrix)),
        ],
        "standard deviation": [
            np.std(matrix, axis=1).tolist(),
            np.std(matrix, axis=0).tolist(),
            float(np.std(matrix)),
        ],
        "max": [
            np.max(matrix, axis=1).tolist(),
            np.max(matrix, axis=0).tolist(),
            int(np.max(matrix)),
        ],
        "min": [
            np.min(matrix, axis=1).tolist(),
            np.min(matrix, axis=0).tolist(),
            int(np.min(matrix)),
        ],
        "sum": [
            np.sum(matrix, axis=1).tolist(),
            np.sum(matrix, axis=0).tolist(),
            int(np.sum(matrix)),
        ],
    }
