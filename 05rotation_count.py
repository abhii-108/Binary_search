#Find the Rotation Count in Rotated Sorted array
#Given an array arr[] of size N having distinct numbers sorted in increasing order and the array has been right rotated 
#(i.e, the last element will be cyclically shifted to the starting position of the array) k number of times, the task is to find the value of k.


def countRotation(arr):

    # If we find the index position of the mininum element then we will come to know how much time the array is rotated to its right or left 
    # for right rotation we have to return len(arr) - min_val_pos 
    # For left rotation we have to return min_val_pos

    N = len(arr)
    (start, end) = (0, len(arr)-1)

    while start <= end:
        # print(f' value of start is {start}')
        # print(f' value of end is {end}')
        mid = round(start+(end-start)//2)
        #print(f'value of mid is {mid}')
        #mid = round((start+end)/2)
        # We need to find the previous to mid and next to mid position to compare if the mid is the smaller than both 
        next = (mid+1) % N 
        prev = (mid+N-1) % N
       
        if (arr[mid] <= arr[prev]) and (arr[mid] <= arr[next]):
            print(f'Number of time it is Left sorted in given {arr} is  {mid}')
            print(f'Number of time it is Right sorted in given {arr} is {N-mid}')
            return mid

       ## Our minimumn value will be always present in the unsorted region so we alway need to find the unsorted region 
        elif arr[0] < arr[mid]:
            #if start value is less then mid then unsorted region is right side of mid 
            start  = mid + 1
        
        elif arr[mid] < arr[end]:            
            end = mid - 1
            
        #else condition is return if given array is fully sorted and there is no rotation happended 
        else:
            return 0
    

print(f'{countRotation([11,12,15,18,2,5,6,8])}')

print(f'{countRotation([8,11,12,15,18,2,3,4,5,6])}')

print(f'{countRotation([15,18,2,5,6,8,11,12])}')

print(f'{countRotation([2,5,6,8,11,12])}')