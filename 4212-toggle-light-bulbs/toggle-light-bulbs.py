class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        l=[]
        s=set(bulbs)
        for i in s:
            if bulbs.count(i)%2!=0:
                l.append(i)
        l.sort()
        return l
