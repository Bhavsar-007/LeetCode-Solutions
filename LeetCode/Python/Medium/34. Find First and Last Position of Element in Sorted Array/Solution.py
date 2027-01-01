class Solution(object):
    def searchRange(self, nums, target):
        lst = []
        for i in range(len(nums)):
            if nums[i] == target:
                lst.append(i)
        if not lst:
            return [-1,-1]
        return [lst[0], lst[-1]]