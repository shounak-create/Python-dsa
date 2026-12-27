class Linkedlist:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_list(list):
    curr = list
    prev = None
    while curr:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    return prev

def reverse_list_k(list,count):
    curr = list
    prev = None
    i = 0
    while i<count and curr:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
        i+=1
    list.next = curr
    return prev

def checkpalindrome(list):
    prev = None
    slow = list
    fast = list
    while fast:
        fast = fast.next.next
        slow = slow.next
    nxt = fast.next
    fast.next = slow
    while slow:
        nxt.next = slow
        slow.next = nxt.next