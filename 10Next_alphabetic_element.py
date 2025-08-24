#Given an array of letters sorted in ascending order, find the smallest letter in the the array which is greater than a given key/given letter. . 


def next_alphabetic(arr,k):

    (start,end) = (0, len(arr)-1)
    res = '#'

    while start <= end:

        mid = start+((end-start)//2)

        if arr[mid] == k :
            ## Even though the element is matched but we have to give the next element
            ## if the given element is matched and it is the last element then we return #
            ## We can return directly arr[mid+1] as if mid is first or last in array then we have to return next element or # respectively 
            start = mid + 1 

        elif arr[mid] < k:
            start = mid + 1
        
        elif arr[mid] > k :
            res = arr[mid]
            end = mid - 1
        else :
            return res 
    return res 

print(f"next alphabetic of element in arr is {next_alphabetic(['a','c','f','h','i'],'g')}")

print(f"next alphabetic of element in arr is {next_alphabetic(['a','c','f','h','i'],'d')}")

print(f"next alphabetic of element in arr is {next_alphabetic(['a','c','f','h','i'],'b')}")
        
