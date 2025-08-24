# Given an infinite sorted array consisting 0s and 1s. The problem is to find the index of first ‘1’ in that array. As the array is infinite, therefore it is guaranteed that number ‘1’ will be present in the array.

# Example:

# Input : arr[] = {0, 0, 1, 1, 1, 1} 
# Output : 2

def find_first_pos_sorted_arr(arr):

    start = 0
    end = 1 

    while (arr[end] < 1):
        start = end 
        end = end * 2 
    print(f'start is {start} and end is {end}')
    pos = -1
    while (start <= end ):

        mid = start + ((end-start)//2)

        if (arr[mid] == 1):
            pos = mid 
            end = mid - 1

        elif (arr[mid] < 1):
            start = mid + 1

        #Even if we comment below elif then also our code run correctly it is of no use 
        elif (arr[mid] > 1):
            print('inside else')
            end = mid - 1
        else:
            return pos 
    
    return pos 


arr = [0,0,0,0,0,0,0,0,0, 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0, 1, 1, 1, 1, 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
#target = 160
print(f'first index pos of 1s is {find_first_pos_sorted_arr(arr)}')

         
