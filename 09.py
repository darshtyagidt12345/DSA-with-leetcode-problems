class Solution:
    def reverse(self,v:str) -> str:
        return v[::-1]
    def isPalindrome(self, x: int) -> bool:
        if self.reverse(str(x)) == str(x):
            return True
        return False
s = Solution()
print(s.isPalindrome(565))