class Solution:
    def longestPalindrome(self, s: str) -> str:
        sys.setrecursionlimit(5000)
        n = len(s)
        f = [[-1] * (n+1) for _ in range(n+1)]
        ans = (0, 0)
        anslen = 0

        for i in range(n):
            f[i][i] = True
            f[i][i+1] = True
            ans = (i, i+1)
            anslen = 1

        for i in range(n):
            for j in range(1, n):
                if i-j < 0: continue
                if i+j <= n:
                    f[i-j][i+j] = f[i-j+1][i+j-1] and (s[i-j] == s[i+j-1])
                    if f[i-j][i+j]:
                        newlen = 2*j 
                        if newlen > anslen:
                            anslen = newlen
                            ans = i-j, i+j

                if i+j+1 <= n:
                    f[i-j][i+j+1] = f[i-j+1][i+j] and (s[i-j] == s[i+j])
                    if f[i-j][i+j+1]:
                        newlen = 2*j+1
                        if newlen > anslen:
                            anslen = newlen
                            ans = i-j, i+j+1
        print(ans)
        return s[ans[0]:ans[1]]