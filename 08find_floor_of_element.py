# to find  the floor of the given number 
# Eg if 7.8 is given then its floor is 7 and ceil is 8 
# but we have given interger not decimal
# If given integer is present in array then return the array else return greatest element which is smaller then given element. 


def findfloor(arr,k):

    (start,end) = (0,len(arr)-1)
    res = -1

    while start <= end:

        mid = start+((end-start)//2)


        if arr[mid] == k :
            return k
        
        elif arr[mid] < k:
            res = arr[mid]
            start = mid + 1

        elif arr[mid] > k :
            end = mid -1 
    
    return res 

print(f'floor of element in arr is {findfloor([1,2,3,4,8,10,10,12,19],5)}')

print(f'floor of element in arr is {findfloor([1,2,3,4,8,10,10,12,19],13)}')

print(f'floor of element in arr is {findfloor([1,2,3,4,8,10,10,12,19],9)}')

print(f'floor of element in arr is {findfloor([1,2,3,4,8,10,10,12,19],11)}')