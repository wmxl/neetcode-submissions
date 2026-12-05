class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        f = {}
        f[""] = True
        def dfs(s, wordDict):
            if s in f:
                return f[s]
            
            for word in wordDict:
                idx = s.find(word)
                if idx == -1:
                    continue
                res = dfs(s[:idx], wordDict) and dfs(s[idx + len(word):], wordDict)
                if res: 
                    f[s] = True
                    return True
            f[s] = False
            return False

        return dfs(s, wordDict)
