class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        a = []
        d = False
        y = 0
        for x in range(numRows):
            a.append([])
        for x in s:
            if y == numRows-1 or d == True:
                a[y].append(x)
                y-=1
                d = True if y != 0 else False
                continue
            a[y].append(x)
            y+=1
        d = []
        for x in a:
            for y in x:
                d.append(y)
        return "".join(d)
s = Solution()
print(s.convert("Deepak", 3))
