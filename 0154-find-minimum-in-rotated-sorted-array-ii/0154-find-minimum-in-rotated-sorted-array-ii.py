class Solution:
    def findMin(self, nums: list[int]) -> int:
        left=0
        right=len(nums)-1

        while left<=right:
            mid=left+(right-left)//2
            if nums[left]==nums[mid]==nums[right]:
                left+=1
                right-=1
            elif nums[mid]<=nums[right]:
                right-=1
            else:
                left+=1
        return nums[left-1]
        