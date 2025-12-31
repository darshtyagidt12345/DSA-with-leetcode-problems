class Solution:    
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        a = []
        ls = ""
        for x in range(len(s)):
            ls = ""
            for y in range(x,len(s)):
                if s[y] not in ls:
                    ls += s[y]
                else:
                    break
            a.append(ls)
        ls = [len(x) for x in a]                    
        return max(ls)

s = Solution()
print(s.lengthOfLongestSubstring("abcabcbb"))