class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n=len(points)
        p=[-1]*n

        def union(a,b):
            a=find(a)
            b=find(b)
            if a!=b:
                p[b]=a
                return True
            return False
        def find(a):
            if p[a]<0:return a
            p[a]=find(p[a])
            return p[a]
        def mah(a,b):
            return abs(a[0]-b[0])+abs(a[1]-b[1])
        cost=0

        for u,v,c in sorted([(i,j,mah(points[i],points[j]))for i in range(n) for j in range(i+1,n)],key=lambda x:x[2]):
            if union(u,v):cost+=c

        return cost