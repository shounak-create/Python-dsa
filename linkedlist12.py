class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_list(values):
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next

def to_list(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result

def reversed(head):
    curr = head
    prev = None

    while curr:
        nxt = curr.next

        curr.next = prev

        prev = curr
        curr = nxt

    return prev

def middle_node(head):
    slow = head
    fast = head
    while fast is not None or fast.next is not None:
        slow =slow.next
        fast = fast.next.next
    while slow:
        print(slow.val)


def max_subarray(nums):
    curr = nums[0]
    best = nums[0]
    for i in range(len(nums)):
        curr = max(nums[i],curr+nums[i])
        best = max(best,curr)
    return best

print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print(max_subarray([1]))
print(max_subarray([5, 4, -1, 7, 8]))
print(max_subarray([-3, -1, -2]))