class Solution:
    def setZeroes(self, ma: List[List[int]]) -> None:
        n, m = len(ma), len(ma[0])
        first_col = False
        for i in range(n):
            if ma[i][0] == 0: first_col = True

        for i in range(n):
            for j in range(m):
                if ma[i][j] == 0:
                    ma[i][0] = 0
                    if j != 0:
                        ma[0][j] = 0
        # print(ma)
        for i in range(1, n):
            if ma[i][0] == 0:
                for j in range(m):
                    ma[i][j] = 0
        # print(ma)
        for j in range(1, m):
            if ma[0][j] == 0:
                for i in range(n):
                    ma[i][j] = 0

        # print(ma)
        if ma[0][0] == 0:
            for j in range(m):
                ma[0][j] = 0
        if first_col:
            for i in range(n):
                ma[i][0] = 0

        

        
        