class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        l=[(abs(nums[i]),nums[i]) for i in range(len(nums))]
        l.sort(reverse=True)
        c=l[0][1]*l[1][1]
        if(c<0):
            return c*(-1)*(10**5)
        return c*(10**5)


        