# Need to search the position of element in reversed sorted array 

from typing import List 

def binary_search_reverse(arr: List[int], element: int) -> int:
    ...
    """
    Perform binary search on a reversed sorted array to find the index of the given element.

    Args:
        arr (List[int]): The sorted array to search within.
        element (int): The element to search for in the array.

    Returns:
        int: The index of the element if found, otherwise -1.
    """

    start: int = 0 
    end: int = len(arr) - 1

    while (start <= end):

        mid: int = round((start+end) / 2)

        if arr[mid] == element:
            return mid

         # In this case we need look at right half of the array as it reverse sorted. So smaller element will be on right side of array          
        elif arr[mid] > element:
            start = mid + 1
            
        # In this case we need look at left half of the array as it reverse sorted. So larger element will be on left side of array
        elif arr[mid] < element:
            end = mid - 1

    return (-1)




print(binary_search_reverse([10,9,8,7,6,5,4,3,2,1],8))

print(binary_search_reverse([10,9,8,7,6,5,4,3,2,1],4))

