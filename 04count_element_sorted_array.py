#Given a sorted array which contain duplicate value
#we need to find the total number of given element in sorted array 
# Note: Try to use binary search as given array is sorted. 

## For this question we first need to find the first occurence of the given element 
# Then we need to find the last occurence of the given element 
# Then we need to return (last-first + 1 )


def firstOccurence(arr,k):
    
    start, end = 0, len(arr)

    res=0 ## to store result 

    while start <= end:

        #find mid
        mid = start+(end-start)//2

        #condition to find k in mid and that to it's first occurence 

        if arr[mid] == k :
            res = mid 
            end = mid-1
        
        elif arr[mid] < k:
            start = mid + 1

        elif arr[mid] > k: 
            end = mid -1 
    
    return res 

def lastOccurence(arr,k):
    start, end = 0, len(arr)
    res = 0 

    while start <= end:

        ## find mid

        mid = start+(end-start)//2

        if arr[mid] == k :
            res = mid 
            start = mid+1
        
        elif arr[mid] < k :

            start = mid + 1
        
        elif arr[mid] > k :
            end = mid - 1

    return res 


def countElement(arr,k):

    last = lastOccurence(arr,k)
    first = firstOccurence(arr,k)

    return (last-first+1)


print(f'Total occurence of 10 in given arr is {countElement([2,4,10,10,10,18,20],10)}')


















