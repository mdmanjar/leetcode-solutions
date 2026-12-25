class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        mp=[None]*26

        for word in wordDict:
            idx=ord(word[0])-97
            mp[idx]=(word,mp[idx])
        ans=[]
        temp=[]

        def dfs(start):
            if start==len(s):
                ans.append(' '.join(temp))
                return
            node=mp[ord(s[start])-97]

            while node:
                word,next=node
                if s.startswith(word,start):
                    temp.append(word)
                    dfs(start+len(word))
                    temp.pop()
                node=next
        dfs(0)

        return ans
        