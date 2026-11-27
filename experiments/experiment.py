
import time
import numpy as np


class Experiment:
    """
    Measures the execution time of searching algorithms.
    """

    def measure(self, algorithm, data, target, repetitions=100):
        """
        Measures the average execution time of a search algorithm.
        """

        # Store the execution times
        execution_times = []

        # Repeat the experiment
        for _ in range(repetitions):

            # Start measuring time
            start_time = time.perf_counter()

            # Execute the searching algorithm
            result = algorithm.search(data, target)

            # Stop measuring time
            end_time = time.perf_counter()

            # Calculate the execution time
            execution_time = end_time - start_time

            # Store the measured time
            execution_times.append(execution_time)

        # Calculate the average execution time
        average_time = np.mean(execution_times)

        return result, average_time
