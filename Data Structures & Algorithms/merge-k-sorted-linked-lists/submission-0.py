# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        master = []
        for node in lists:
            while node:
                master.append(node.val)
                node = node.next
        
        if len(master) == 0:
            return None
        
        sorted = self.mergeSort(master, 0, len(master) - 1)

        prev = None
        for i in sorted[::-1]:
            prev = ListNode(i, prev)
        return prev


    def mergeSort(self, arr, s, e):
        if e - s <= 0:
            return arr
        
        m = (s + e) // 2
        self.mergeSort(arr, s, m)
        self.mergeSort(arr, m + 1, e)

        self.merge(arr, s, m, e)

        return arr

    def merge(self, arr, s, m, e):
        L = arr[s: m + 1]
        R = arr[m + 1: e + 1]
        i = 0
        j = 0
        k = s

        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            
            k += 1
        
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len (R):
            arr[k] = R[j]
            j += 1
            k += 1