# Given a nearly sorted array such that the give element can be present at i or i-1 or i+1 index position 


def ele_in_nearly_sorted(arr,k):

    (start, end) = (0,len(arr)-1)

    while start <= end :

        mid = start+((end-start)//2)

        if arr[mid] == k:
            return mid 
        ## we also need to check the boundary condition that if mid is the first or last element 
        #or You can say both mid and start/end pointing to same position
        elif (arr[mid-1] > arr[start]) and(arr[mid-1] == k):
            return (mid-1)

        elif (arr[mid+1] < arr[end]) and (arr[mid+1] == k):
            return (mid+1)
        
        elif (arr[mid] < k):
            start = mid + 2
        
        elif (arr[mid] > k):
            end = mid - 1
        else:
            return -1 


        

print(f'Find element pos in given array {ele_in_nearly_sorted([5,10,20,40,30],30)}')

print(f'Find element pos in given array {ele_in_nearly_sorted([5,10,30,50,40,60],50)}')