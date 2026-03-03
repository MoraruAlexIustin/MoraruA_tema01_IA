def manhatten(v1, v2):
    """
    Calculates the Manhattan distance between two vectors of arbitrary lengths.

    The function computes the sum of the absolute differences of their coordinates. 
    If the vectors are of unequal length, the missing dimensions of the shorter 
    vector are treated as 0 (implicit zero-padding).

    

    Args:
        v1 (list[float/int]): The first vector/coordinate list.
        v2 (list[float/int]): The second vector/coordinate list.

    Returns:
        float/int: The L1 norm (sum of absolute differences) between the two vectors.

    Examples:
        >>> manhatten([1, 2], [4, 6])
        7  # Calculated as |1-4| + |2-6|
        >>> manhatten([10, 5], [2])
        13 # Calculated as |10-2| + |5-0|
    """
    sum = 0
    if(len(v1) < len(v2)):
        v1, v2 = v2, v1
    for i in range(len(v1)):
        if (i > len(v2)-1):
            dif = v1[i]
        else:
            dif = v1[i] - v2[i]
        sum += abs(dif)
    return sum

def strToArr(string):
    """
    Parses a space-separated string of numbers into a list of integers.

    This function splits the input string by any whitespace, converts each 
    substring into an integer, and returns a concrete list.

    Args:
        string (str): A string containing numbers separated by spaces 
                      (e.g., "10 20 30").

    Returns:
        list[int]: A list of integers extracted from the string.

    Raises:
        ValueError: If the string contains non-numeric characters that 
                    cannot be converted to an integer.

    Example:
        >>> strToArr("5 10 15")
        [5, 10, 15]
    """
    return list(map(int, string.split()))