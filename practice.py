def two_sum_indices(nums, target):
    seen = {}  # Using a dict because we need the indices
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:  # O(1) instant lookup!
            return [seen[complement], i]
        seen[num] = i


def consecutive_elements(arr,k):
    sets = []
    higher = 0
    highest = 0
    best_start = 0
    for i in range(k):
        sets.append(arr[i])
        highest += arr[i]

    for i in range(1,len(arr)):
        higher = higher + arr[i]- arr[i-k]
        best_start = i - k + 1

        if higher > highest:
            highest = highest

    for i in range(best_start, best_start + k):
        sets.append(arr[i])

    return [sets,highest]