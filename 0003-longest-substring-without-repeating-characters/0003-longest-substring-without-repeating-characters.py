class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans=0
        mp=[False]*128
        left=0

        for right,c in enumerate(s):
            while mp[ord(c)]:
                mp[ord(s[left])]=False
                left+=1
            ans=max(ans,right-left+1)
            mp[ord(c)]=True
        return ans
        