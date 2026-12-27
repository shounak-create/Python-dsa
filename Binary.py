



def search_insert(nums,target):
    left,right = 0,len(nums)
    while left<=right:
        mid = left + (right - left)//2
        if nums[mid] == target:
            return mid
        elif nums[mid]<target:
            left = mid + 1
        else:
            right = mid -1
    if nums[left] == target:
        return left + 1
    else:
        return right






print(search_insert([1, 3, 5, 6], 5))     # 2    (found at index 2)
print(search_insert([1, 3, 5, 6], 2))     # 1    (would go between 1 and 3)
print(search_insert([1, 3, 5, 6], 7))     # 4    (would go at the end)
print(search_insert([1, 3, 5, 6], 0))     # 0    (would go at the front)