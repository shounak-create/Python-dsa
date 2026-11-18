# Given an array of integers nums and an integer target, return the indices of the two numbers such that they add up to target. Assume exactly one solution exists, and you may not use the same element twice.


def twosum(arr,target):
    for i in range(len(arr)):
        for j in range(len(arr)):
            if j == i:
                continue
            else:
                if arr[i] + arr[j] == target:
                    return i+1,j+1


arr = [2,3,5,1,6]
target=4
print(twosum(arr,target))
