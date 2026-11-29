class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        n,m = len(matrix), len(matrix[0])
        dp = {}
        def dfs(i,j,prev):

            if i < 0 or j < 0 or i >= n or j >= m or matrix[i][j] <=prev:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            prev = matrix[i][j]
            dp[(i,j)] = 1 + max(
                dfs(i+1,j,prev),
                dfs(i,j+1,prev),
                dfs(i-1,j,prev),
                dfs(i,j-1,prev)
            )
            return dp[(i,j)]
        res = 0
        for i in range(n):
            for j in range(m):
                res = max(res,dfs(i,j,-1))
        return res


            