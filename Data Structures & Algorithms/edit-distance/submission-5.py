class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n,m =  len(word1),len(word2)
        dp = {}
        def dfs(i,j):
            if i == n:
                return m-j
            if j == m:
                return n-i
            if (i,j) in dp:
                return dp[(i,j)]
            res = float("inf")
            if word1[i] == word2[j]:
                res = min(res, dfs(i+1,j+1))
            else:
                res = min(res,1+dfs(i,j+1),1+dfs(i+1,j),1+dfs(i+1,j+1))
            dp[(i,j)] = res
            return res 
        return dfs(0,0)