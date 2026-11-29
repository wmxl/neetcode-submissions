class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ma = 0
        dis = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        m, n = len(grid), len(grid[0])
        v = set()

        def bfs(x, y):
            v.add((x, y))
            ans = 1
            q = deque([(x, y)])
            while q:
                (i, j) = q.popleft()
                # print(i,j)
                for di in dis:
                    (x, y) = (i + di[0], j + di[1])
                    # print(x,y)
                    if x < 0 or y < 0 or x >= m or y >= n: continue
                    if (x, y) in v or grid[x][y] == 0: continue
                    q.append((x, y))
                    v.add((x, y))
                    ans += 1
            nonlocal ma 
            ma = max(ma, ans)
        
        for x in range(m):
            for y in range(n):
                if (x, y) in v or grid[x][y] == 0: continue
                bfs(x, y)

        return ma
