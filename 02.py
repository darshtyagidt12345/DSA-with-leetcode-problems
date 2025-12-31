
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
     
        
class Solution:
    def findLen(self,l:ListNode) -> int:
        curr = l
        le = 0
        while curr != None:
            le+=1
            curr = curr.next
        return le
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        ans = ListNode()
        curr = ans
        carry = 0
        mlen = max(self.findLen(l1),self.findLen(l2))
        for x in range(mlen):
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            digit = (carry+v1+v2)%10
            carry = (carry+v1+v2)//10
            curr.val = digit
            print(digit,carry,v1,v2)
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            if(x == mlen-1):
                curr.next = ListNode() if carry != 0 else None
            else:
                curr.next = ListNode()
            curr = curr.next
        print(carry)
        if carry != 0 :
            curr.val = carry
        return ans

def printLs(ls:ListNode)->int:
    while ls != None:
        print(ls.val)
        ls = ls.next
s = Solution()
a = ListNode(9,ListNode(9,ListNode(9)))
b = ListNode(9,ListNode(9,ListNode(9,ListNode(9,ListNode(9,ListNode(9,ListNode(9,ListNode(9))))))))
printLs(s.addTwoNumbers(a,b))