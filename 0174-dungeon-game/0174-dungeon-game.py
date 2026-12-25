class Solution:
    def calculateMinimumHP(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def can(start_hp: int) -> bool:
            # best[i][j] = max remaining HP we've used to reach (i, j) in this check
            best = [[-1] * n for _ in range(m)]

            def dfs(i: int, j: int, hp: int) -> bool:
                hp += grid[i][j]
                if hp <= 0:
                    return False
                if i == m - 1 and j == n - 1:
                    return True
                if hp <= best[i][j]:
                    return False
                best[i][j] = hp

                return (i + 1 < m and dfs(i + 1, j, hp)) or (
                    j + 1 < n and dfs(i, j + 1, hp)
                )

            return dfs(0, 0, start_hp)

        left, right = 1, 10**7
        while left < right:
            mid = left + (right - left) // 2
            if can(mid):
                right = mid
            else:
                left = mid + 1
        return left


