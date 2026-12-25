class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        nums = [(e, i) for i, e in enumerate(nums)]
        n = len(nums)
        ans = [0] * n

        def dfs(i, j):
            if i >= j:
                return
            m = (j + i) // 2
            dfs(i, m)
            dfs(m + 1, j)
            merge(i, m, j)

        def merge(left, mid, right):
            i = left
            j = mid + 1
            temp = []

            while i <= mid and j <= right:
                if nums[i][0] > nums[j][0]:
                    ans[nums[i][1]] += right - j + 1
                    temp.append(nums[i])
                    i += 1
                else:
                    temp.append(nums[j])
                    j += 1

            nums[left:right + 1] = temp + nums[i:mid + 1] + nums[j:right + 1]

        dfs(0, n - 1)
        return ans