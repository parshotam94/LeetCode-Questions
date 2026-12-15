class DSU:
    def __init__(self, n):
        self.rank=[0]*(n+1)
        self.parent=[i for i in range(n+1)]
    def find(self, node):
        if self.parent[node]!=node:
            self.parent[node]=self.find(self.parent[node])
        return self.parent[node]
    def union(self, u, v):
        pu=self.find(u)
        pv=self.find(v)
        if pu==pv:
            return 
        if self.rank[pu]<self.rank[pv]:
            self.parent[pv]=pu
        elif self.rank[pv]<self.rank[pu]:
            self.parent[pu]=pv 
        else:
            self.parent[pu]=pv
            self.rank[pv]+=1
class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        ds=DSU(n)
        components=n
        extras=0
        for u, v in connections:
            if ds.find(u)==ds.find(v):
                extras+=1
            else:
                ds.union(u, v)
                components-=1
        req=components-1
        if extras>=req:
            return req 
        else:
            return -1