class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        m,n=len(board),len(board[0])
        root={}

        for word in words:
            temp=root

            for c in word:
                temp=temp.setdefault(c,{})
            temp['#']=word
        ans=[]

        def dfs(i,j,r):

            if r is None:return
            if '#' in r:
                ans.append(r['#'])
                del r['#']
            if not (-1<i<m and -1<j<n and board[i][j] in r):
                return

            x=board[i][j]

            board[i][j]='.'

            dfs(i+1,j,r[x])
            dfs(i,j-1,r[x])
            dfs(i-1,j,r[x])
            dfs(i,j+1,r[x])
            board[i][j]=x
        for i in range(m):
            for j in range(n):
                dfs(i,j,root)
        return ans