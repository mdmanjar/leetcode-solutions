class dsu:

    def __init__(self,n):
        self.p=[-1]*n
    
    def union(self,a,b):
        a=self.find(a)
        b=self.find(b)

        if a==b:return False
        if self.p[a]>self.p[b]:
            a,b=b,a
        self.p[a]+=self.p[b]
        self.p[b]=a
        return True

    def find(self,a):
        if self.p[a]<0:return a
        self.p[a]=self.find(self.p[a])
        return self.p[a]
    
class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        edges=[(u,v,c,i) for i,(u,v,c) in enumerate(edges)]
        edges.sort(key=lambda x:x[2])

        def mst(force=-1,skip=-1):
            cost=0
            count=0
            uf=dsu(n)
            if force!=-1:
                u,v,c,_=edges[force]
                uf.union(u,v)
                cost+=c
                count+=1
            for i,(u,v,c,_) in enumerate(edges):
                if i in (force,skip):continue
                if uf.union(u,v):
                    count+=1
                    cost+=c
                if count==n-1:break

            return cost if count==n-1 else math.inf
        base=mst()
        pseudo_critical=[]
        critical=[]
        for i in range(len(edges)):
            if base<mst(skip=i):
                critical.append(edges[i][-1])
            elif base==mst(force=i):
                pseudo_critical.append(edges[i][-1])
        return [critical,pseudo_critical]


        