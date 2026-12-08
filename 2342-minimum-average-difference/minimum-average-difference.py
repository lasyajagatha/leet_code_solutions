class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        s=sum(nums)
        l=[0 for i in range(len(nums))]
        r=[0 for i in range(len(nums))]
        for i in range(len(nums)-1):
            l[i]=((s-nums[i])//(len(nums)-1-i))
            s=s-nums[i]
        l[len(nums)-1]=0
        k=0
        for i in range(len(nums)):
            k=k+nums[i]
            r[i]=(k//(i+1))
        m=abs(r[0]-l[0])
        p=0
        print(l,r)
        for i in range(len(nums)):
            if(abs(r[i]-l[i])<m):
                m=abs(r[i]-l[i])
                p=i
        return p
        
        