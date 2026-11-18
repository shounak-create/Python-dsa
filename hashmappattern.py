def contains_duplicate(nums):
    seen = {}
    for i,n in enumerate(nums):
        if n in seen.values():
            return "duplicate present"
        else:
            seen[i] = n
    return False

nums = [7, 0]
# print(contains_duplicate(nums))

# def is_anagram(arr):
#     anogram = []
#     for i in arr:
#         if len(anogram) == 0:
#             anogram.append(i)
#         if len(anogram[0]) == len(i):
#             for j in i:
#                 if j in anogram[0]:
#                     pass
#                 else:
#                     return False
#         else:
#             return "No match"
#
#     return True

def is_anagram(s,t):
    if len(s) == len(t):
        for i in range(len(s)):
            if s[i] in t:
                pass
            else:
                return False

        return True

# print(is_anagram("rat", "car"))
print(contains_duplicate([5, 5]))
print(contains_duplicate([7, 0]))
print(is_anagram("aab", "abb"))
print(is_anagram("listen", "silent"))
# Group Anagrams. Hint: what can you use as a dict key so all anagrams collide?
# def group_anagram(words):
#     result =[]
#
#     for i in words:
#         if len(result) == 0:
#             result.append(i)
#         for j in result:
