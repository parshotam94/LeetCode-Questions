
import heapq
import collections

class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:

        manhattan = lambda p1, p2: abs(p1[0]-p2[0]) + abs(p1[1]-p2[1])

        n = len(points)
        adj = collections.defaultdict(list)

        # Build complete graph
        for i in range(n):
            for j in range(i+1, n):
                d = manhattan(points[i], points[j])
                adj[i].append((d, j))
                adj[j].append((d, i))

        mst_wt = 0
        pq = [(0, 0)]
        vis = [False] * n

        while pq:
            wt, node = heapq.heappop(pq)

            if vis[node]:
                continue

            mst_wt += wt
            vis[node] = True

            for wt, v in adj[node]:
                if not vis[v]:
                    heapq.heappush(pq, (wt, v))

        return mst_wt
