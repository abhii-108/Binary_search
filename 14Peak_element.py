# FIND PEAK ELEMENT IN AN ARRAY:

# A peak element is an element that is greater than its neighbors.

# Given an input array nums, where nums[i] ≠ nums[i+1], find a peak element and return its index.

# The array may contain multiple peaks, in that case return the index to any one of the peaks is fine.

# You may imagine that nums[-1] = nums[n] = -∞.

# Example :

# Input: nums = [1,2,3,1]
# Output: 2
# Explanation: 3 is a peak element and your function should return the index number 2.


def find_peak(arr):

    (start,end) = (0, len(arr)-1)

    while start <= end :

        mid = start + ((end-start)//2)

        if (mid > 0 and mid < (len(arr)-1)):
            
            #first condition / criteria 
            if (arr[mid] > arr[mid-1]) and (arr[mid] > arr[mid+1]):
                #this is the peak element 
                return mid 
            
            elif (arr[mid] < arr[mid - 1]):
                end = mid - 1
            elif (arr[mid] < arr[mid+1]):
                start = mid + 1

        elif (mid == 0):
            if(arr[mid] > arr[mid+1]):
                return mid 
            # else:
            #     return mid+1
        elif (mid == len(arr)-1):
            if(arr[mid] > arr[mid-1]):
                return mid
            # else:
            #     return mid -2 
            
    return -1



nums = [1,2,1,3,5,6,4]
print(f'peak element pos is  {find_peak(nums)}')

nums2 = [1,2,3,1]
print(f'peak element pos is  {find_peak(nums2)}')

nums3 = [10,1,5,6,15]
print(f'peak element pos is  {find_peak(nums3)}')
