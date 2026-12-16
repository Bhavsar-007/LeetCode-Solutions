class Solution(object):
    def longestSubarray(self, nums):
        longest_count = 1
        prev_count = 0
        n = len(nums)
        i = 0

        while i < n:
            count = 1
            curr = i

            while curr + 1 < n and nums[curr] <= nums[curr + 1]:
                count += 1
                curr += 1

            longest_count = max(longest_count, min(n, count + 1))

            if i > 0 and nums[i-1] <= nums[i]:
                longest_count = max(longest_count, prev_count + count)

            prev_count = count
            i = curr + 1

        return longest_count