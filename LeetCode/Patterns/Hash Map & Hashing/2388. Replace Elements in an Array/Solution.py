class Solution(object):
    def arrayChange(self, nums, operations):
        for i in range(len(nums)):
            for j in range(len(operations)):
                if nums[i] == operations[j][0]:
                    nums[i] = operations[j][1]
        return nums