class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for x in range(len(nums)):
            for y in range(len(nums)):
                if x == y:
                    break
                if nums[x] + nums[y] == target:
                    return [x, y]
s = Solution()
print(s.twoSum([3,3,4,3],6))
            