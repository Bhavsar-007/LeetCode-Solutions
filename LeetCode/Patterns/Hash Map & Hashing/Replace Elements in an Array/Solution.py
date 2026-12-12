class Solution(object):
    def arrayChange(self, nums, operations):
        pos = { num: i for i, num in enumerate(nums)}
        