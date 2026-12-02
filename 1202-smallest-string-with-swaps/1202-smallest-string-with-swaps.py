class UnionFind:
    def __init__(self, n:int):
        self.root=[i for i in range(n)]
        self.rank=[1 for _ in range(n)]
    def find(self, val:int)->int:
        if self.root[val]==val:
            return val
        self.root[val]=self.find(self.root[val])
        return self.root[val]
    def union(self, x: int, y: int)->None:
        root_x, root_y=self.find(x), self.find(y)
        if root_x!=root_y:
            if self.rank[root_x]>self.rank[root_y]:
                self.root[root_y]=root_x
            elif self.rank[root_x]<self.rank[root_y]:
                self.root[root_x]=root_y
            else:
                self.root[root_y]=root_x
                self.rank[root_x]+=1
        def connected(self, x: int, y: int)->bool:
            return self.find(x)==self.find(y)
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n=len(s)
        uf=UnionFind(n)
        for x, y in pairs:
            uf.union(x, y)
        alias=defaultdict(list)
        for i in range(n):
            root=uf.find(i)
            alias[root].append(s[i])
        for i in alias:
            alias[i].sort(reverse=True)
        res=[]
        for i in range(n):
            res.append(alias[uf.find(i)].pop())
        return ''.join(res)