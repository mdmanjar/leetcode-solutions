class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        grid=[]
        temp=[['.']*n for _ in range(n)]
        col=[False]*n
        pos_dig=[False]*(n*2)
        neg_dig=[False]*(n*2)



        def dfs(r):
            if r==n:
                grid.append([''.join(e) for e in temp])
                return
            for c in range(n):
                if not col[c] and not pos_dig[r+c] and not neg_dig[n+r-c]:
                    col[c]=True
                    pos_dig[r+c]=True
                    neg_dig[n+r-c]=True
                    temp[r][c]='Q'
                    dfs(r+1)
                    col[c]=False
                    pos_dig[r+c]=False
                    neg_dig[n+r-c]=False
                    temp[r][c]='.'
        dfs(0)
        return grid
        