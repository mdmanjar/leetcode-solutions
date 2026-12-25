class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        row=[[False]*10 for _ in range(10)]
        col=[[False]*10 for _ in range(10)]
        box=[[False]*10 for _ in range(10)]
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val != '.':
                    d = int(val)
                    row[r][d] = col[c][d] = box[(r // 3) * 3 + (c // 3)][d] = True
        def dfs(r,c):
            if r==9:return True
            if c==9:return dfs(r+1,0)
            if board[r][c]!='.':
                return dfs(r,c+1)
            for n in range(1,10):
                x=n
                if not row[r][x] and not col[c][x] and not box[r//3*3+c//3][x]:
                    row[r][x] = col[c][x] = box[r//3*3+c//3][x]=True
                    board[r][c]=str(n)
                    if dfs(r,c+1):return True
                    row[r][x]= col[c][x] = box[r//3*3+c//3][x]=False
                    board[r][c]='.'
            return False
        dfs(0,0)



