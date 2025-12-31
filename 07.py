class Solution:
    def reverse(self, x: int) -> int:
        t = True
        if abs(x) != x:
            t = False
        x = str(abs(x))
        a = [i for i in x]
        a.reverse()
        x = "".join(a)
        x = int(x)
        if x>2147483647:
            return 0
        x = "-"+str(x) if not t else str(x)
        return int(x)

s = Solution()
print(s.reverse(-123))