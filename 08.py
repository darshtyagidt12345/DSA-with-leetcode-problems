class Solution:
    def myAtoi(self, s: str) -> int:
        try:
            s = s.strip()
            a = int(s)
            if abs(a) > 2147483647:
                if(s[0] == "-"):
                    return -2147483648
                return 2147483647
            return a
        except:
            if s[:2] =="+-" or s[:2] =="-+":
                return 0
            a = ["0","1","2","3","4","5","6","7","8","9"]
            s = s.strip()
            d = []
            for x in range(len(s)):
                if x == 0 and (s[x] == "-" or s[x] == "+"):
                    d.append(s[x])
                    continue
                if s[x] not in a:
                    break
                d.append(s[x])
            if d == [] or d == ["-"] or d == ["+"]:
                return 0
            a = int("".join(d))
            if abs(a) > 2147483647:
                if(d[0] == "-"):
                    return -2147483648
                return 2147483647
            return a
s = Solution()
print(s.myAtoi("+-11e530408314"))