class Solution:
    def solve(self, grid: List[List[str]]) -> None:
        sys.setrecursionlimit(100000)
        print(sys.getrecursionlimit())
        m, n = len(grid), len(grid[0])
        if m < 3 or n < 3: return
        v1 = set()
        def dfs(x, y):
            # print(f"dfs {x} {y} {grid[x][y]}")
            if x == 0 or y == 0 or x == m-1 or y == n-1:
                if grid[x][y] == 'O': return False
                else: return True
            
            if(x, y) in v or grid[x][y] == 'X': return True

            v.add((x, y))
            v1.add((x, y))

            a1 = dfs(x+1,y) 
            a2 = dfs(x,y+1)
            a3 = dfs(x-1,y)
            a4 = dfs(x,y-1)
            if a1 == a2 == a3 == a4 == True:
                v.add((x,y))
                return True
            else: 
                return False

        for i in range(1, m-1):
            for j in range(1, n-1):
                if (i,j) in v1:
                    continue
                v = set()
                if dfs(i, j):
                    for x, y in v:
                        grid[x][y] = 'X'

