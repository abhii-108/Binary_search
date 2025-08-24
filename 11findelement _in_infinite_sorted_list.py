# Suppose you have a sorted array of infinite numbers, how would you search an element in the array?

# Since array is sorted, the first thing clicks into mind is binary search, but the problem here is that we don’t know size of array.
# If the array is infinite, that means we don’t have proper bounds to apply binary search. So in order to find position of key, first we find bounds and then apply binary search algorithm.

# Let low be pointing to 1st element and high pointing to 2nd element of array, Now compare key with high index element,
# -if it is greater than high index element then copy high index in low index and double the high index.
# -if it is smaller, then apply binary search on high and low indices found.

def find_element(arr,k):

    # defining the two pointer
    start = 0 
    end = 1 

    while (k >= arr[end]):
        start = end 
        end = end * 2

    # we will get out start and end value now we need to find the given element between start and end 
        
    while start <= end :

        mid = start + ((end-start)//2)

        if (arr[mid] == k ):
            return mid 
        
        elif (arr[mid] > k ):
            end = mid - 1 
        
        elif (arr[mid] < k):
            start = mid +  1
        else :
            return -1 
        
arr = [3, 5, 7, 9, 10, 90, 100, 130, 140, 160, 170,180,190,200,220,230,260]
target = 160
print(f'pos of target in arr is {find_element(arr,target)}')