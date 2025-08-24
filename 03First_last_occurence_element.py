#FIND FIRST AND LAST POSITIONS OF AN ELEMENT IN A SORTED ARRAY:

from typing import List

def first_occurernce(arr: List, element: int) -> int:

    start: int = 0
    end: int = len(arr) - 1

    res: int = -1 

    while (start <= end):

        mid: int = round((start+end)/2)

        if arr[mid] == element:
            res = mid 
            end = mid - 1
        
        elif arr[mid] > element:
            end = mid - 1
        
        elif arr[mid] < element:
            start = mid + 1
        
    return res

#print(first_occurernce([2,4,5,6,10,10,10,18,20],10))


def last_occurernce(arr: List, element: int) -> int:

    start: int = 0
    end: int = len(arr) - 1

    res_last: int = -1 

    while (start <= end):

        mid: int = round((start+end)/2)

        if arr[mid] == element:
            res_last = mid 
            start = mid + 1
        
        elif arr[mid] > element:
            end = mid - 1
        
        elif arr[mid] < element:
            start = mid + 1
        
    return res_last

print(f'last occurent of 10 is {last_occurernce([2,4,5,6,10,10,10,18,20],10)}')

print(f'first occurent of 10 is {first_occurernce([2,4,5,6,10,10,10,18,20],10)}')
