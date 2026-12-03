class Solution:
    def solve(self, grid: List[List[str]]) -> None:
        sys.setrecursionlimit(100000)
        print(sys.getrecursionlimit())
        m, n = len(grid), len(grid[0])
        if m < 3 or n < 3: return
        v1 = set()
        v2 = set()
        def dfs(x, y):
            # print(f"dfs {x} {y} {grid[x][y]}")
            if x == 0 or y == 0 or x == m-1 or y == n-1:
                if grid[x][y] == 'O': return False
                else: return True
            
            if (x,y) in v1 or (x, y) in v or grid[x][y] == 'X': return True
            if (x,y) in v2: return False

            v.add((x, y))

            if dfs(x+1,y) and dfs(x,y+1) and dfs(x-1,y) and dfs(x,y-1):
                v1.add((x,y))
                return True
            v2.add((x,y))
            return False

        for i in range(1, m-1):
            for j in range(1, n-1):
                v = set()
                if dfs(i, j):
                    for x, y in v:
                        grid[x][y] = 'X'
                    v1 |= v
                else:
                    v2 |= v

