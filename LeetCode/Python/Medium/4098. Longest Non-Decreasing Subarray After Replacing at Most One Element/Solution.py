class Solution(object):
    def longestSubarray(self, nums):
        n = len(nums)
        left = [1] * n
        right = [1] * n

        longest_count = 1

        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                left[i] = left[i-1] + 1

        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                right[i] = right[i+1] + 1

        longest_count = min(n, max(left) + 1)

        for i in range(1, n-1):
            if nums[i-1] <= nums[i+1]:
                count = left[i-1] + right[i+1] + 1
                longest_count = max(longest_count, count)

        return longest_count