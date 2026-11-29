class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        visited = set()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        ans = 0

        def bfs():
            print("bfs")
            while q:
                for _ in range(len(q)):
                    i, j = q.popleft()
                    for di, dj in directions:
                        x, y = i + di, j + dj
                        if not (0 <= x < m and 0 <= y < n): continue
                        if (x, y) in visited: continue
                        if grid[x][y] == '0': continue
                        visited.add((x, y))
                        q.append((x, y))

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and (i, j) not in visited:
                    ans += 1
                    visited.add((i, j))
                    q = deque([(i, j)])
                    bfs()
        
        return ans
