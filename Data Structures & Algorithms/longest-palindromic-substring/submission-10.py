class Solution:
    def longestPalindrome(self, s: str) -> str:
        sys.setrecursionlimit(5000)
        n = len(s)
        ff = {}
        ans = (0, 0)
        anslen = 0
        def dfs(start, end):
            # print(start, end)
            nonlocal anslen, ans
            if start == end-1: 
                if 1 > anslen:
                    anslen = 1
                    ans = (start, end)
                return True
            if start == end: 
                return True
            if (start, end) in ff:
                return ff[(start,end)]
            
            if s[start] == s[end-1]:
                if dfs(start+1, end-1):
                    newlen = end - start
                    if newlen > anslen:
                        anslen = newlen
                        ans = (start, end)
                    ff[start,end] = True
                    return True
                
            dfs(start, end - 1)
            dfs(start + 1, end)
            
            ff[start,end] = False
            return False
                    
        dfs(0, n)
        # print(ans)
        return s[ans[0]:ans[1]]