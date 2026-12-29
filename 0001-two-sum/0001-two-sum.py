class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mp={}

        for i,e in enumerate(nums):
            if target-e in mp:return [mp[target-e],i]
            mp[e]=i
        return [-1,-1]
            
        