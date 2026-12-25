class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        p=defaultdict(int)
        s=0
        p[0]=1
        c=0
        for i in range(len(nums)):
            s=s+nums[i]
            c=c+p[s-k]
            p[s]+=1
       
        return c





