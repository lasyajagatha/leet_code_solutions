class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        st=set(s)
        q=list(st)
        if len(st)<=k:
            return 0
        l=[]
        for i in st:
            l.append(s.count(i))
        h=[(l[i],q[i]) for i in range(len(st))]
        h.sort()
        m=len(st)
        c,i=0,0
        while(m>k):
            c=c+h[i][0]
            i+=1
            m-=1
        return c

