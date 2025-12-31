class Solution:
    def avg(self,nums:list[int]) -> float:
        return sum(nums)/len(nums)
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        a = nums1 + nums2
        a.sort()
        if len(a) % 2 == 1:
            return a[len(a)//2]
        else:
            avg = self.avg([a[len(a)//2],a[(len(a)//2)-1]])
            return avg
        
s = Solution()
print(s.findMedianSortedArrays([0,0], [0,0]))