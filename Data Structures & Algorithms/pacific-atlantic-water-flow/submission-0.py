class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        pac = [[False] * n for _ in range(m)]
        atl = [[False] * n for _ in range(m)]
        dis = [(1, 0),(-1, 0), (0, 1), (0, -1)]
        start_p = []
        start_a = []
        for i in range(m):
            pac[i][0] = True
            atl[i][n-1] = True
            start_p.append((i, 0))
            start_a.append((i, n-1))
        for j in range(n):
            pac[0][j] = atl[m-1][j] = True
            start_p.append((0, j))
            start_a.append((m-1, j))

        def bfs(start, v):
            q = deque(start)
            while q:
                xx, yy = q.popleft()
                for di in dis:
                    x, y = xx + di[0], yy + di[1]
                    if not (0 <= x < m and 0 <= y < n ): continue
                    if v[x][y] or grid[x][y] < grid[xx][yy]: continue

                    v[x][y] = True
                    q.append((x, y))

        bfs(start_p, pac)
        bfs(start_a, atl)
        ans = []
        for i in range(m):
            for j in range(n):
                if pac[i][j] and atl[i][j]:
                    ans.append([i, j])
        return ans
