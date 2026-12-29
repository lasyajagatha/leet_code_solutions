class Solution:
    def __init__(self):
        self.k=[]
    def per(self,nums,vis,i,l):
        if i==len(nums):
            print(l)
            self.k.append(l[:])
            return
        for j in range(len(nums)):
            if vis[j]==0:
                vis[j]=1
                l[i]=nums[j]
                self.per(nums,vis,i+1,l)
                vis[j]=0



    def permute(self, nums: list[int]) -> list[list[int]]:
        l=[0 for i in range(len(nums))]
        vis=[0 for i in range(len(nums))]
        self.per(nums,vis,0,l)
        return self.k


        