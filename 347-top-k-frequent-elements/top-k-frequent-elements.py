class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        s=set(nums)
        l=list(s)
        m=[]
        for i in l:
            m.append(nums.count(i))
        p=[(m[i],l[i]) for i in range(len(l))]
        p.sort(reverse=True)
        y=[]
        i=0
        while(k>0):
            y.append(p[i][1])
            i+=1
            k-=1
        return y

        