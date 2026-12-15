
class DSU:
    def __init__(self, n):
        self.rank = [0] * n
        self.parent = [i for i in range(n)]

    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return

        if self.rank[pu] < self.rank[pv]:
            self.parent[pu] = pv
        elif self.rank[pv] < self.rank[pu]:
            self.parent[pv] = pu
        else:
            self.parent[pu] = pv
            self.rank[pv] += 1


class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        ds = DSU(26)

        # First process all equality equations
        for e in equations:
            if e[1] == '=':
                u = ord(e[0]) - ord('a')
                v = ord(e[3]) - ord('a')
                ds.union(u, v)

        # Then check inequality equations
        for e in equations:
            if e[1] == '!':
                u = ord(e[0]) - ord('a')
                v = ord(e[3]) - ord('a')

                if ds.find(u) == ds.find(v):
                    return False

        return True
