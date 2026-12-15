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
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n=len(edges)
        ds=DSU(n)
        ans=[]
        for u, v in edges:
            if ds.find(u)==ds.find(v):
                ans.append(u)
                ans.append(v)
            else:
                ds.union(u, v)
        return ans
        