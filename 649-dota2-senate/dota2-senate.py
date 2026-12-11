class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        d=deque()
        r=deque()
        for i in range(len(senate)):
            if senate[i]=='R':
                r.append(i)
            else:
                d.append(i)
        while d and r:
            if d[0]<r[0]:
                r.popleft()
                x=d.popleft()
                d.append(x+len(senate))
            else:
                d.popleft()
                x=r.popleft()
                r.append(x+len(senate))
        return 'Radiant' if r else 'Dire'
                