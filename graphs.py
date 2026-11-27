
import pandas as pd
import matplotlib.pyplot as plt

# Read the experimental results
df = pd.read_csv("results/results.csv")

# Define dataset types
dataset_types = ["Increasing", "Decreasing", "Random"]

# Create a separate graph for each dataset type
for dataset_type in dataset_types:

    # Filter the data
    dataset = df[df["Dataset"] == dataset_type]

    # Plot Linear Search
    plt.plot(
        dataset["Input Size"],
        dataset["Linear Time"],
        marker="o",
        label="Linear Search"
    )

    # Plot Binary Search
    plt.plot(
        dataset["Input Size"],
        dataset["Binary Time"],
        marker="o",
        label="Binary Search"
    )

    # Add graph information
    plt.title(dataset_type + " Dataset")
    plt.xlabel("Input Size")
    plt.ylabel("Execution Time (seconds)")

    plt.xscale("log")
    plt.yscale("log")

    plt.legend()
    plt.grid(True)

    # Save the graph
    plt.savefig("graphs/" + dataset_type.lower() + "_comparison.png")

    # Display the graph
    plt.show()

    # Clear the previous graph
    plt.clf()

print("All graphs were created successfully!")
