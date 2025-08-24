# we need to first find the min value location present in the given array


def find_min_val_index(arr):

    (start,end) = (0, len(arr)-1)
    N = len(arr)

    while start <= end :

        mid = start+((end-start)//2)


        # we need to find the previous and next value and make sure that edge/bounded condition satisfy so that prev & next value doesn't point out of index error 

        prev = (mid+N-1)%N 
        next = (mid+1)%N


        if (arr[prev] >= arr[mid]) and (arr[next] >= arr[mid]):
            return mid 
        
        # This condition means from 0 to mid position the array is sorted so we have to check other half of array 
        elif (arr[0] < arr[mid]):
            start = mid + 1 

        elif (arr[mid] < arr[end]):
            end = mid - 1
        
        else:
            return -1 
        
def binary_search(arr, element,start, end ):
    # start= 0 
    # end= len(arr) - 1
    start = start
    end = end-1

    while start <= end:
        # Get the midpoint index of the array
        mid= round((start + end) / 2)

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

def find_element(arr,k):

    min_loc = find_min_val_index(arr)

    # left_array = binary_search(arr[0:min_loc],k)
    # right_array = binary_search(arr[min_loc:],k)

    left_array = binary_search(arr,k,0,min_loc)
    right_array = binary_search(arr,k,min_loc,len(arr))

    return max(left_array,right_array) 


print(f'location of element in sorted array is {find_element([11,12,14,15,18,2,5,6,8],5)}')

print(f'location of element in sorted array is {find_element([11,12,14,15,18,2,5,6,8],12)}')

print(f'location of element in sorted array is {find_element([11,12,14,15,18,2,5,6,8],18)}')


        