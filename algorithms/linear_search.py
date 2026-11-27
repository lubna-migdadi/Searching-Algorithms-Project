
# Import the base class
from algorithms.search_algorithm import SearchAlgorithm


class LinearSearch(SearchAlgorithm):
    
    #Implements the Linear Search algorithm.
    

    def search(self, data, target):
        # Check each element from the beginning of the list
        for i in range(len(data)):

            # Compare the current element with the target
            if data[i] == target:

                # Return the index if the target is found
                return i

        # Return -1 if the target is not found
        return -1
