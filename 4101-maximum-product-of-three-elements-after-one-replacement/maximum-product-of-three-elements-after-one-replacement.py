class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        l=[(abs(nums[i]),nums[i]) for i in range(len(nums))]
        l.sort(reverse=True)
        c=l[0][0]*l[1][0]
        return c*(10**5)


        