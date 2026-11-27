
# Import the base class
from algorithms.search_algorithm import SearchAlgorithm


class BinarySearch(SearchAlgorithm):
    """
Implements the Recursive Binary Search algorithm.
The input data must be sorted in ascending order.
"""

    def search(self, data, target):
        # Start searching from the first to the last index
        return self.binary_search(data, 0, len(data) - 1, target)

    def binary_search(self, data, low, high, target):

        # Check if the search range is empty
        if low > high:
            return -1

        # Calculate the middle index
        mid = (low + high) // 2

        # Check if the middle element is the target
        if target == data[mid]:
            return mid

        # Search the left half
        if target < data[mid]:
            return self.binary_search(data, low, mid - 1, target)

        # Search the right half
        if target > data[mid]:
            return self.binary_search(data, mid + 1, high, target)
