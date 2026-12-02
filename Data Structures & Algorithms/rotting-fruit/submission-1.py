class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dis = [(1, 0),(-1, 0), (0, 1), (0, -1)]
        start = []
        dist = 0
        def bfs():
            q = deque(start)
            while q:
                for _ in range(len(q)):
                    i, j = q.popleft()
                    for di in dis:
                        x, y = i + di[0], j + di[1]
                        if not (0 <= x < m and 0 <= y < n ): continue
                        if grid[x][y] == 2 or grid[x][y] == 0: continue
                        q.append((x, y))
                        grid[x][y] = 2
                nonlocal dist
                dist += 1

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    start.append((i, j))
        print(start)
        if start:
            bfs()
            dist -= 1
        print(grid)
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1
        return dist