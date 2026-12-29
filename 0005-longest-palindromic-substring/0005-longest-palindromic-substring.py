class Solution:
    def longestPalindrome(self, s: str) -> str:
        start=0
        length=0

        def check(left,right):
            nonlocal length,start
            while left>=0 and right<len(s) and s[left]==s[right]:
                left-=1
                right+=1
            left+=1
            right-=1
            if right-left+1>length:
                length=right-left+1
                start=left
        for i in range(len(s)):
            if length/2>len(s)-i+1:break
            check(i,i)
            check(i,i+1)
        return s[start:start+length]

