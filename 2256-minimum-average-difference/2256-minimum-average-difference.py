
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0

        mini = float('inf')
        res = 0

        for i in range(n):
            prefix += nums[i]

            left_avg = prefix // (i + 1)

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = (total - prefix) // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < mini:
                mini = diff
                res = i

        return res
