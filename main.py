
import pandas as pd
import numpy as np
from pathlib import Path

from algorithms.linear_search import LinearSearch
from algorithms.binary_search import BinarySearch
from experiments.data_generator import DataGenerator
from experiments.experiment import Experiment


# Create objects
generator = DataGenerator()
linear = LinearSearch()
binary = BinarySearch()
experiment = Experiment()


# Define input sizes and dataset types
input_sizes = [1000, 10000, 100000, 1000000]
dataset_types = ["Increasing", "Decreasing", "Random"]

# Define the number of repetitions
repetitions = 100

# Store all experimental results
results = []


# Run experiments
for size in input_sizes:

    for dataset_type in dataset_types:

        # Generate the dataset
        if dataset_type == "Increasing":
            data = generator.generate_increasing(size)

        elif dataset_type == "Decreasing":
            data = generator.generate_decreasing(size)

        else:
            data = generator.generate_random(size)

        # Select a target from the dataset
        target = data[size // 2]

        # Prepare sorted data for Binary Search
        if dataset_type == "Increasing":
            binary_data = data
        else:
            binary_data = np.sort(data)

        # Measure Linear Search
        linear_result, linear_time = experiment.measure(
            linear, data, target, repetitions
        )

        # Measure Binary Search
        binary_result, binary_time = experiment.measure(
            binary, binary_data, target, repetitions
        )

        # Verify the results
        if linear_result == -1 or data[linear_result] != target:
            raise ValueError("Linear Search returned an incorrect result.")

        if binary_result == -1 or binary_data[binary_result] != target:
            raise ValueError("Binary Search returned an incorrect result.")

        # Store the results
        results.append({
            "Dataset": dataset_type,
            "Input Size": size,
            "Target": target,
            "Linear Result": linear_result,
            "Linear Time": linear_time,
            "Binary Result": binary_result,
            "Binary Time": binary_time
        })

        print(dataset_type, size, "completed successfully.")


# Convert results into a DataFrame
df = pd.DataFrame(results)

# Define the results folder
project_folder = Path(__file__).resolve().parent
results_folder = project_folder / "results"

# Create the folder if it does not exist
results_folder.mkdir(exist_ok=True)

# Save results to CSV
csv_path = results_folder / "results.csv"
df.to_csv(csv_path, index=False)

print("\nAll experiments completed successfully!")
print("Total experiments:", len(results))
print("Results saved to:", csv_path)
