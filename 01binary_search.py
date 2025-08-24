## Writing the basic algorithm of binary search 

def bs(arr,element):
  
    # We need to pointer which will be start and end 
    # start will be at index pos 0 
    # end will be at index pos length of arr - 1

    # We need to to find the mid point of arr for the we use formula (start + end)/2 
    # another formula if length of array is bigger so that we dont face error to store it value as a int datatype we use  (start + ((end -start)/2) )
    # we have to use round function which will give the output as a integer not decimal 

    #Stop condition is whenever start pointer is less than equal to end pointer. if both are pointing to same index we can say length of index is 1 


    start = 0 
    end = len(arr) - 1

    while start <= end :
        # getting mid point(mid index pos) of the array
        mid = round((start + end)/2)

        #case1: first check if the current value of mid element is same as the given element 
        if arr[mid] == element:
            return mid

        #As the array is sorted we need to check if the mid value is smaller or greater then the given element.
        #Based on that we have to check the other half of array and leave the other half 

        # First checking the mid value with element if mid value greater then element then check the left side of the array
        elif arr[mid] > element:
            end = mid - 1
        
        #Second check if mid value is smaller then the given element if yes then increase the start value and check the right side of array  
        elif arr[mid] < element:
            start = mid + 1

    # if given value is not found then return -1
    return (-1) 

print(bs([1,2,3,4,5,6,7,8,9,10],3))




from typing import List

def binary_search(arr: List[int], element: int) -> int:
    """
    Perform binary search on a sorted array to find the index of the given element.

    Args:
        arr (List[int]): The sorted array to search within.
        element (int): The element to search for in the array.

    Returns:
        int: The index of the element if found, otherwise -1.
    """

    start: int = 0 
    end: int = len(arr) - 1

    while start <= end:
        # Get the midpoint index of the array
        mid: int = round((start + end) / 2)

        # Check if the current value at mid is equal to the given element
        if arr[mid] == element:
            return mid

        # If the mid value is greater than the given element, search the left half of the array
        elif arr[mid] > element:
            end = mid - 1
        
        # If the mid value is smaller than the given element, search the right half of the array
        elif arr[mid] < element:
            start = mid + 1

    # If the element is not found, return -1
    return (-1)
