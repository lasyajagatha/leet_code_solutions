class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        s,a=0,0
        p=defaultdict(lambda:-1 )
        p[0]=0
        if len(nums)==1:
            return False
        for j,i in enumerate(nums):
            s=s+i
            if p[s%k]!=-1   :
                if j-p[s%k]>1 or (j-p[s%k]==1 and s%k==0):
                    return True
            if p[s%k]==-1:
                p[s%k]=j
        return False
        