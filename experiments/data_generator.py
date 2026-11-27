
import numpy as np


class DataGenerator:
    """
    Generates datasets for searching algorithm experiments.
    """

    def generate_increasing(self, size):
        """Generate numbers in increasing order."""
        return np.arange(size)

    def generate_decreasing(self, size):
        """Generate numbers in decreasing order."""
        return np.arange(size - 1, -1, -1)

    def generate_random(self, size):
        """Generate numbers in random order."""
        data = np.arange(size)

        # Shuffle the elements randomly
        np.random.shuffle(data)

        return data
