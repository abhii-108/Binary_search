#Given a sorted array, find the element in the array which has minimum difference with the given number. . 

def bs(arr,k):

    (start,end) = (0, len(arr)-1)

    while start <= end :

        mid = start + ((end-start)//2)

        if (arr[mid] == k):
            return 0 
        
        elif (arr[mid] > k ):
            end = mid - 1

        elif (arr[mid] < k):
            start = mid + 1

    print(f'start is {start} and end is {end}')

    ## now finding difference 
    start_dif = abs(k - arr[start] )
    end_dif = abs(k - arr[end])

    if  start_dif <= end_dif:
        return start
    else:
        return end
    
print(f'minimum difference with the given number is {bs([2,5,6,8,11,12,14,15,18,],17)}')