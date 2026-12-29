class Solution:
    def __init__(self):
        self.k=[]
    def paranthesis(self,n,ocnt,ccnt,l,i):
        if i==n:
            y="".join(l)
            self.k.append(y)
            return
        if ocnt<(n//2):
            l[i]='('
            self.paranthesis(n,ocnt+1,ccnt,l,i+1)
        if ccnt<ocnt:
            l[i]=')'
            self.paranthesis(n,ocnt,ccnt+1,l,i+1)
            
    def generateParenthesis(self, n: int) -> list[str]:
        k=[]
        l=[0 for i in range(2*n)]
        self.paranthesis(2*n,0,0,l,0)
        return self.k
        