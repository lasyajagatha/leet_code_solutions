class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        h=defaultdict(lambda : -1)
        for i in range(len(nums)):
            if nums[i]==0:
                nums[i]=-1
        m,s=0,0
        for k,i in enumerate(nums):
            s=s+i
            if s==0:
                if k>m:
                    m=k+1
            if h[s]!=-1:
                if k-h[s]>m:
                    m=k-h[s]
            else:
                h[s]=k
        return m

